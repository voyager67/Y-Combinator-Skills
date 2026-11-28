"""Typed contracts shared by the CLI, orchestrator, modality router, and adapters."""

from __future__ import annotations

import base64
import binascii
import re
from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class Modality(str, Enum):
    TEXT = "text"
    IMAGE = "image"
    AUDIO = "audio"
    PDF = "pdf"


@dataclass(frozen=True)
class ContentPart:
    modality: Modality
    mime_type: str = "text/plain"
    data_b64: str | None = None
    text: str | None = None
    transcript: str | None = None
    description: str | None = None
    filename: str | None = None

    def validate(self) -> None:
        if self.modality is Modality.TEXT:
            if not (self.text or self.transcript) or self.data_b64:
                raise ValueError("Text content parts require text and cannot contain media bytes.")
            return
        if self.modality is Modality.AUDIO and self.transcript and not self.data_b64:
            return
        if not re.fullmatch(r"[A-Za-z0-9!#        if not re.fullmatch(r"[A-Za-z0-9!#$&^_.+-]+/[A-Za-z0-9!#$&^_.+-]+", self.mime_type):
            raise ValueError("Media content requires a valid MIME type.")
        if not self.data_b64:
^_.+-]+/[A-Za-z0-9!#        if not re.fullmatch(r"[A-Za-z0-9!#$&^_.+-]+/[A-Za-z0-9!#$&^_.+-]+", self.mime_type):
            raise ValueError("Media content requires a valid MIME type.")
        if not self.data_b64:
^_.+-]+", self.mime_type):
            raise ValueError("Media content requires a valid MIME type.")
        normalized_mime = self.mime_type.lower()
        if self.modality is Modality.IMAGE and not normalized_mime.startswith("image/"):
            raise ValueError("Image content requires an image/* MIME type.")
        if self.modality is Modality.AUDIO and not (
            normalized_mime.startswith("audio/") or normalized_mime.startswith("video/")
        ):
            raise ValueError("Audio content requires an audio/* or video/* MIME type.")
        if self.modality is Modality.PDF and normalized_mime != "application/pdf":
            raise ValueError("PDF content requires the application/pdf MIME type.")
        if not self.data_b64:
            raise ValueError(f"{self.modality.value} content part requires base64 media data.")
        if len(self.data_b64) > 4 * ((25_000_000 + 2) // 3) + 4:
            raise ValueError("Media content exceeds the 25 MB per-file limit.")
        try:
            decoded = base64.b64decode(self.data_b64, validate=True)
        except (binascii.Error, ValueError) as exc:
            raise ValueError("Media content is not valid base64.") from exc
        if len(decoded) > 25_000_000:
            raise ValueError("Media content exceeds the 25 MB per-file limit.")

    def bytes(self) -> bytes:
        if not self.data_b64:
            return b""
        try:
            return base64.b64decode(self.data_b64, validate=True)
        except (binascii.Error, ValueError) as exc:
            raise ValueError("Media content is not valid base64.") from exc

    @classmethod
    def text_part(cls, text: str, *, filename: str | None = None) -> ContentPart:
        return cls(Modality.TEXT, text=text, filename=filename)


@dataclass(frozen=True)
class LLMRequest:
    system_prompt: str
    user_prompt: str
    parts: tuple[ContentPart, ...] = ()
    model: str = ""
    max_output_tokens: int = 1800
    temperature: float = 0.2


@dataclass(frozen=True)
class LLMResponse:
    text: str
    model: str
    input_tokens: int | None = None
    output_tokens: int | None = None
    provider_request_id: str | None = None


@dataclass
class AgentHandoff:
    agent_id: str
    role: str
    status: str
    summary: str
    recommendations: list[str] = field(default_factory=list)
    risks: list[str] = field(default_factory=list)
    evidence_needed: list[str] = field(default_factory=list)
    next_actions: list[str] = field(default_factory=list)
    confidence: float = 0.5

    def validate(self) -> None:
        if not isinstance(self.summary, str) or not self.summary.strip():
            raise ValueError("Handoff summary must be a non-empty string.")
        for key in ("recommendations", "risks", "evidence_needed", "next_actions"):
            value = getattr(self, key)
            if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
                raise ValueError(f"Handoff field {key} must be a list of strings.")
        if self.status not in {"complete", "needs-input"}:
            raise ValueError("Handoff status must be 'complete' or 'needs-input'.")
        if isinstance(self.confidence, bool) or not isinstance(self.confidence, (int, float)) or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("Handoff confidence must be a number between 0 and 1.")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, value: dict[str, Any], *, agent_id: str, role: str) -> AgentHandoff:
        allowed = {
            "status",
            "summary",
            "recommendations",
            "risks",
            "evidence_needed",
            "next_actions",
            "confidence",
        }
        cleaned = {key: value[key] for key in allowed if key in value}
        handoff = cls(agent_id=agent_id, role=role, **cleaned)
        handoff.validate()
        return handoff


def safe_response_metadata(response: LLMResponse) -> dict[str, Any]:
    """Return usage metadata only; never include provider response bodies."""
    return {
        "model": response.model,
        "input_tokens": response.input_tokens,
        "output_tokens": response.output_tokens,
        "provider_request_id": response.provider_request_id,
    }
