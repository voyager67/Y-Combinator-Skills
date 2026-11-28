"""Provider adapters implemented with the Python standard library only."""

from __future__ import annotations

import json
import mimetypes
import os
import re
import secrets
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any, Protocol

from .models import ContentPart, LLMRequest, LLMResponse, Modality


class ProviderError(RuntimeError):
    """A provider request failed; message contains no credentials or raw response body."""


class Provider(Protocol):
    name: str
    supported_modalities: frozenset[Modality]

    def generate(self, request: LLMRequest) -> LLMResponse: ...

    def transcribe(self, part: ContentPart) -> str: ...


@dataclass
class HTTPProvider:
    name: str
    model: str
    api_key: str | None
    timeout: int = 90
    base_url: str = ""

    def _post_json(self, path: str, payload: dict[str, Any], headers: dict[str, str]) -> dict[str, Any]:
        url = self.base_url.rstrip("/") + path
        body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
        request = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                decoded = response.read().decode("utf-8")
                parsed = json.loads(decoded)
                if not isinstance(parsed, dict):
                    raise ProviderError(f"{self.name} returned a non-object response.")
                return parsed
        except urllib.error.HTTPError as exc:
            raise ProviderError(f"{self.name} request failed with HTTP {exc.code}.") from None
        except (urllib.error.URLError, TimeoutError, OSError):
            raise ProviderError(f"{self.name} request failed; check connectivity and endpoint configuration.") from None
        except json.JSONDecodeError:
            raise ProviderError(f"{self.name} returned invalid JSON.") from None

    def transcribe(self, part: ContentPart) -> str:
        raise ProviderError(f"{self.name} does not provide audio transcription.")


def _auth_headers(api_key: str, extra: dict[str, str] | None = None) -> dict[str, str]:
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    if extra:
        headers.update(extra)
    return headers


def _data_uri(part: ContentPart) -> str:
    return f"data:{part.mime_type};base64,{part.data_b64 or ''}"


class OpenAIProvider(HTTPProvider):
    supported_modalities = frozenset({Modality.TEXT, Modality.IMAGE, Modality.PDF})

    def __init__(self, model: str | None = None, api_key: str | None = None, timeout: int = 90):
        key = api_key or os.getenv("OPENAI_API_KEY")
        if not key:
            raise ProviderError("OPENAI_API_KEY is required for the OpenAI provider.")
        super().__init__("openai", model or os.getenv("YC_SKILLS_OPENAI_MODEL", "gpt-6.2-sol"), key, timeout, "https://api.openai.com/v1")

    def generate(self, request: LLMRequest) -> LLMResponse:
        content: list[dict[str, Any]] = [{"type": "input_text", "text": request.user_prompt}]
        for part in request.parts:
            if part.modality is Modality.IMAGE:
                content.append({"type": "input_image", "image_url": _data_uri(part), "detail": "auto"})
            elif part.modality is Modality.PDF:
                content.append({"type": "input_file", "filename": part.filename or "input.pdf", "file_data": _data_uri(part)})
            elif part.modality is Modality.TEXT:
                content.append({"type": "input_text", "text": part.text or part.transcript or ""})
            else:
                raise ProviderError(f"OpenAI adapter cannot pass {part.modality.value} directly to Responses.")
        payload = {
            "model": request.model or self.model,
            "instructions": request.system_prompt,
            "input": [{"role": "user", "content": content}],
            "max_output_tokens": request.max_output_tokens,
            "temperature": request.temperature,
            "store": False,
        }
        data = self._post_json("/responses", payload, _auth_headers(self.api_key or ""))
        text = data.get("output_text")
        if not text:
            fragments: list[str] = []
            for item in data.get("output", []):
                for block in item.get("content", []):
                    if block.get("type") == "output_text":
                        fragments.append(str(block.get("text", "")))
            text = "\n".join(fragments)
        if not isinstance(text, str) or not text.strip():
            raise ProviderError("OpenAI returned no text output.")
        usage = data.get("usage", {})
        return LLMResponse(
            text=text,
            model=str(data.get("model", request.model or self.model)),
            input_tokens=_optional_int(usage.get("input_tokens")),
            output_tokens=_optional_int(usage.get("output_tokens")),
            provider_request_id=str(data.get("id")) if data.get("id") else None,
        )

    def transcribe(self, part: ContentPart) -> str:
        if part.modality is not Modality.AUDIO:
            raise ProviderError("OpenAI transcription accepts audio content only.")
        try:
            part.validate()
        except ValueError as exc:
            raise ProviderError(f"Invalid audio input: {exc}") from None
        raw = part.bytes()
        if len(raw) > 25_000_000:
            raise ProviderError("Audio file exceeds the documented 25 MB transcription limit.")
        raw_filename = part.filename or "audio.bin"
        filename = re.sub(r"[^A-Za-z0-9._-]", "_", raw_filename.replace("\r", "").replace("\n", ""))
        content_type = part.mime_type or mimetypes.guess_type(filename)[0] or "application/octet-stream"
        boundary = "----ycskills" + secrets.token_hex(16)
        chunks = [
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"model\"\r\n\r\ngpt-transcribe\r\n".encode(),
            (
                f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{filename}\"\r\n"
                f"Content-Type: {content_type}\r\n\r\n"
            ).encode(),
            raw,
            f"\r\n--{boundary}--\r\n".encode(),
        ]
        request = urllib.request.Request(
            self.base_url.rstrip("/") + "/audio/transcriptions",
            data=b"".join(chunks),
            headers={
                "Authorization": f"Bearer {self.api_key or ''}",
                "Content-Type": f"multipart/form-data; boundary={boundary}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raise ProviderError(f"OpenAI transcription failed with HTTP {exc.code}.") from None
        except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError):
            raise ProviderError("OpenAI transcription failed; check connectivity and audio format.") from None
        transcript = data.get("text") if isinstance(data, dict) else None
        if not isinstance(transcript, str) or not transcript.strip():
            raise ProviderError("OpenAI transcription returned no transcript.")
        return transcript


class AnthropicProvider(HTTPProvider):
    supported_modalities = frozenset({Modality.TEXT, Modality.IMAGE, Modality.PDF})

    def __init__(self, model: str | None = None, api_key: str | None = None, timeout: int = 90):
        key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not key:
            raise ProviderError("ANTHROPIC_API_KEY is required for the Anthropic provider.")
        super().__init__("anthropic", model or os.getenv("YC_SKILLS_ANTHROPIC_MODEL", "claude-sonnet-5-5"), key, timeout, "https://api.anthropic.com/v1")

    def generate(self, request: LLMRequest) -> LLMResponse:
        blocks: list[dict[str, Any]] = [{"type": "text", "text": request.user_prompt}]
        for part in request.parts:
            if part.modality is Modality.IMAGE:
                blocks.append({"type": "image", "source": {"type": "base64", "media_type": part.mime_type, "data": part.data_b64}})
            elif part.modality is Modality.PDF:
                blocks.append({"type": "document", "source": {"type": "base64", "media_type": "application/pdf", "data": part.data_b64}})
            elif part.modality is Modality.TEXT:
                blocks.append({"type": "text", "text": part.text or part.transcript or ""})
            else:
                raise ProviderError(f"Anthropic adapter cannot pass {part.modality.value} directly to Messages.")
        payload = {
            "model": request.model or self.model,
            "system": request.system_prompt,
            "messages": [{"role": "user", "content": blocks}],
            "max_tokens": request.max_output_tokens,
            "temperature": request.temperature,
        }
        headers = {
            "x-api-key": self.api_key or "",
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        data = self._post_json("/messages", payload, headers)
        text = "\n".join(str(block.get("text", "")) for block in data.get("content", []) if block.get("type") == "text")
        if not text.strip():
            raise ProviderError("Anthropic returned no text output.")
        usage = data.get("usage", {})
        return LLMResponse(
            text=text,
            model=str(data.get("model", request.model or self.model)),
            input_tokens=_optional_int(usage.get("input_tokens")),
            output_tokens=_optional_int(usage.get("output_tokens")),
            provider_request_id=str(data.get("id")) if data.get("id") else None,
        )


class GoogleProvider(HTTPProvider):
    supported_modalities = frozenset({Modality.TEXT, Modality.IMAGE, Modality.AUDIO, Modality.PDF})

    def __init__(self, model: str | None = None, api_key: str | None = None, timeout: int = 90):
        key = api_key or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        if not key:
            raise ProviderError("GOOGLE_API_KEY or GEMINI_API_KEY is required for Gemini.")
        self.google_key = key
        super().__init__("google", model or os.getenv("YC_SKILLS_GOOGLE_MODEL", "gemini-3.8-flash"), key, timeout, "https://generativelanguage.googleapis.com/v1beta")

    def generate(self, request: LLMRequest) -> LLMResponse:
        parts: list[dict[str, Any]] = [{"text": request.user_prompt}]
        for part in request.parts:
            if part.modality is Modality.TEXT:
                parts.append({"text": part.text or part.transcript or ""})
            elif part.data_b64:
                parts.append({"inline_data": {"mime_type": part.mime_type, "data": part.data_b64}})
            else:
                raise ProviderError(f"Gemini media part {part.modality.value} has no data.")
        payload = {
            "system_instruction": {"parts": [{"text": request.system_prompt}]},
            "contents": [{"role": "user", "parts": parts}],
            "generationConfig": {
                "maxOutputTokens": request.max_output_tokens,
                "temperature": request.temperature,
                "responseMimeType": "application/json",
            },
        }
        model_name = request.model or self.model
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", model_name):
            raise ProviderError("Gemini model names may contain only letters, digits, dots, underscores, and hyphens.")
        path = f"/models/{model_name}:generateContent"
        data = self._post_json(path, payload, {"x-goog-api-key": self.google_key, "Content-Type": "application/json"})
        candidates = data.get("candidates", [])
        output_parts = candidates[0].get("content", {}).get("parts", []) if candidates else []
        text = "\n".join(str(block.get("text", "")) for block in output_parts if isinstance(block, dict) and "text" in block)
        if not text.strip():
            raise ProviderError("Gemini returned no text output.")
        usage = data.get("usageMetadata", {})
        return LLMResponse(
            text=text,
            model=request.model or self.model,
            input_tokens=_optional_int(usage.get("promptTokenCount")),
            output_tokens=_optional_int(usage.get("candidatesTokenCount")),
        )


class OllamaProvider(HTTPProvider):
    supported_modalities = frozenset({Modality.TEXT, Modality.IMAGE})

    def __init__(self, model: str | None = None, base_url: str | None = None, timeout: int = 180):
        endpoint = (base_url or os.getenv("YC_SKILLS_OLLAMA_URL", "http://localhost:11434")).rstrip("/")
        super().__init__("ollama", model or os.getenv("YC_SKILLS_OLLAMA_MODEL", "gemma4"), None, timeout, endpoint)

    def generate(self, request: LLMRequest) -> LLMResponse:
        image_parts = [part.data_b64 for part in request.parts if part.modality is Modality.IMAGE and part.data_b64]
        non_image_parts = [part for part in request.parts if part.modality is not Modality.IMAGE]
        if any(part.modality is not Modality.TEXT for part in non_image_parts):
            raise ProviderError("Ollama accepts text and images here; route PDF/audio through the modality router first.")
        prompt_parts = [request.user_prompt]
        prompt_parts.extend(part.text or part.transcript or "" for part in non_image_parts)
        payload = {
            "model": request.model or self.model,
            "messages": [
                {"role": "system", "content": request.system_prompt},
                {"role": "user", "content": "\n\n".join(prompt_parts), "images": image_parts},
            ],
            "stream": False,
            "format": "json",
            "options": {"temperature": request.temperature, "num_predict": request.max_output_tokens},
        }
        data = self._post_json("/api/chat", payload, {"Content-Type": "application/json"})
        message = data.get("message", {})
        text = message.get("content") if isinstance(message, dict) else None
        if not isinstance(text, str) or not text.strip():
            raise ProviderError("Ollama returned no text output.")
        return LLMResponse(
            text=text,
            model=str(data.get("model", request.model or self.model)),
            input_tokens=_optional_int(data.get("prompt_eval_count")),
            output_tokens=_optional_int(data.get("eval_count")),
        )


class MockProvider:
    """Deterministic provider used for unit tests and offline evaluations."""

    name = "mock"
    supported_modalities = frozenset(Modality)

    def __init__(self, responses: list[str] | None = None):
        self.responses = list(responses or [])
        self.calls: list[LLMRequest] = []

    def generate(self, request: LLMRequest) -> LLMResponse:
        self.calls.append(request)
        if not self.responses:
            raise ProviderError("MockProvider has no responses configured.")
        result = self.responses.pop(0)
        return LLMResponse(text=result, model=request.model or "mock-model", input_tokens=40, output_tokens=80)

    def transcribe(self, part: ContentPart) -> str:
        if part.transcript:
            return part.transcript
        raise ProviderError("MockProvider requires a supplied transcript for audio.")


def _optional_int(value: Any) -> int | None:
    if isinstance(value, int) and value >= 0:
        return value
    return None


def create_provider(name: str, model: str | None = None) -> Provider:
    normalized = name.strip().lower()
    if normalized == "openai":
        return OpenAIProvider(model=model)
    if normalized == "anthropic":
        return AnthropicProvider(model=model)
    if normalized in {"google", "gemini"}:
        return GoogleProvider(model=model)
    if normalized == "ollama":
        return OllamaProvider(model=model)
    raise ProviderError(f"Unsupported provider '{name}'. Choose openai, anthropic, google, or ollama.")
