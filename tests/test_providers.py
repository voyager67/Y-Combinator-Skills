from __future__ import annotations

import unittest
from unittest.mock import patch

from ycskills.models import ContentPart, LLMRequest, Modality
from ycskills.providers import (
    AnthropicProvider,
    GoogleProvider,
    MockProvider,
    OllamaProvider,
    OpenAIProvider,
    ProviderError,
    create_provider,
)

REQUEST = LLMRequest(system_prompt="system", user_prompt="user", model="", max_output_tokens=100)


class ProviderTests(unittest.TestCase):
    def test_openai_responses_adapter_and_pdf_content(self) -> None:
        provider = OpenAIProvider(api_key="test-key")
        pdf = ContentPart(Modality.PDF, mime_type="application/pdf", data_b64="JVBERi0=", filename="memo.pdf")
        with patch.object(provider, "_post_json", return_value={
            "id": "resp_test", "model": "test-model", "output_text": '{"status":"complete"}',
            "usage": {"input_tokens": 10, "output_tokens": 5},
        }) as call:
            response = provider.generate(LLMRequest("system", "user", (pdf,), max_output_tokens=100))
        self.assertIn("complete", response.text)
        payload = call.call_args.args[1]
        self.assertEqual(payload["store"], False)
        self.assertEqual(payload["input"][0]["content"][1]["type"], "input_file")

    def test_anthropic_messages_adapter_with_image(self) -> None:
        provider = AnthropicProvider(api_key="test-key")
        image = ContentPart(Modality.IMAGE, mime_type="image/png", data_b64="aGVsbG8=", filename="chart.png")
        with patch.object(provider, "_post_json", return_value={
            "id": "msg_test", "model": "test-model", "content": [{"type": "text", "text": "ok"}],
            "usage": {"input_tokens": 3, "output_tokens": 2},
        }) as call:
            response = provider.generate(LLMRequest("system", "user", (image,), max_output_tokens=20))
        self.assertEqual(response.text, "ok")
        payload = call.call_args.args[1]
        self.assertEqual(payload["messages"][0]["content"][1]["type"], "image")
        self.assertNotIn("temperature", payload)

    def test_gemini_adapter_accepts_audio_pdf_and_image_inline(self) -> None:
        provider = GoogleProvider(api_key="test-key")
        parts = (
            ContentPart(Modality.AUDIO, mime_type="audio/mpeg", data_b64="YXVkaW8="),
            ContentPart(Modality.PDF, mime_type="application/pdf", data_b64="JVBERi0="),
            ContentPart(Modality.IMAGE, mime_type="image/png", data_b64="aGVsbG8="),
        )
        with patch.object(provider, "_post_json", return_value={
            "candidates": [{"content": {"parts": [{"text": '{"status":"complete"}'}]}}],
            "usageMetadata": {"promptTokenCount": 7, "candidatesTokenCount": 8},
        }) as call:
            response = provider.generate(LLMRequest("system", "user", parts))
        self.assertIn("complete", response.text)
        inline = call.call_args.args[1]["contents"][0]["parts"]
        self.assertEqual([item["inline_data"]["mime_type"] for item in inline[1:]], ["audio/mpeg", "application/pdf", "image/png"])

    def test_ollama_adapter_uses_local_chat_endpoint_and_images(self) -> None:
        provider = OllamaProvider(model="qwen2.5:7b", base_url="http://localhost:11434")
        image = ContentPart(Modality.IMAGE, mime_type="image/png", data_b64="aGVsbG8=")
        with patch.object(provider, "_post_json", return_value={"model": "qwen2.5:7b", "message": {"content": '{"status":"complete"}'}}) as call:
            response = provider.generate(LLMRequest("system", "user", (image,)))
        self.assertIn("complete", response.text)
        self.assertEqual(call.call_args.args[0], "/api/chat")
        self.assertEqual(call.call_args.args[1]["messages"][1]["images"], ["aGVsbG8="])

    def test_documented_current_model_defaults_and_environment_overrides(self) -> None:
        with patch.dict("os.environ", {
            "OPENAI_API_KEY": "test-openai",
            "ANTHROPIC_API_KEY": "test-anthropic",
            "GOOGLE_API_KEY": "test-google",
        }, clear=True):
            self.assertEqual(OpenAIProvider().model, "gpt-6.2-sol")
            self.assertEqual(AnthropicProvider().model, "claude-sonnet-5-5")
            self.assertEqual(GoogleProvider().model, "gemini-3.8-flash")
            self.assertEqual(OllamaProvider().model, "gemma4")
        with patch.dict("os.environ", {"YC_SKILLS_OLLAMA_MODEL": "qwen3.5:4b"}, clear=True):
            self.assertEqual(OllamaProvider().model, "qwen3.5:4b")

    def test_mock_provider_is_deterministic(self) -> None:
        provider = MockProvider(['{"ok":true}'])
        self.assertEqual(provider.generate(REQUEST).text, '{"ok":true}')
        self.assertEqual(len(provider.calls), 1)

    def test_media_size_limit_is_25mb_decimal(self) -> None:
        oversized = ContentPart(Modality.IMAGE, mime_type="image/png", data_b64="A" * 33_333_340)
        with self.assertRaisesRegex(ValueError, "25 MB"):
            oversized.validate()

    def test_media_mime_type_must_match_modality(self) -> None:
        invalid_parts = (
            ContentPart(Modality.IMAGE, mime_type="application/pdf", data_b64="AQID"),
            ContentPart(Modality.PDF, mime_type="image/png", data_b64="AQID"),
            ContentPart(Modality.AUDIO, mime_type="image/png", data_b64="AQID"),
        )
        for part in invalid_parts:
            with self.subTest(modality=part.modality, mime_type=part.mime_type), self.assertRaises(ValueError):
                part.validate()

    def test_video_container_is_valid_audio_input_mime(self) -> None:
        ContentPart(Modality.AUDIO, mime_type="video/mp4", data_b64="AQID").validate()

    def test_media_mime_type_rejects_header_injection(self) -> None:
        part = ContentPart(Modality.AUDIO, mime_type="audio/wav\r\nX-Injected: yes", data_b64="AQID")
        with self.assertRaisesRegex(ValueError, "valid MIME type"):
            part.validate()

    def test_gemini_model_name_rejects_path_injection(self) -> None:
        provider = GoogleProvider(model="../../other-endpoint", api_key="test-key")
        with patch.object(provider, "_post_json") as post, self.assertRaisesRegex(ProviderError, "model names"):
            provider.generate(LLMRequest("system", "user"))
        post.assert_not_called()

    def test_non_audio_transcript_cannot_stand_in_for_media(self) -> None:
        for modality in (Modality.IMAGE, Modality.PDF):
            with self.subTest(modality=modality), self.assertRaises(ValueError):
                ContentPart(modality, transcript="not media").validate()

    def test_missing_api_key_fails_closed(self) -> None:
        with patch.dict("os.environ", {}, clear=True), self.assertRaises(ProviderError):
            create_provider("openai")

    def test_openai_transcription_validates_mime_before_http(self) -> None:
        provider = OpenAIProvider(api_key="test-key")
        part = ContentPart(Modality.AUDIO, mime_type="audio/wav\r\nX-Injected: yes", data_b64="YXVkaW8=")
        with patch("ycskills.providers.urllib.request.urlopen") as urlopen, self.assertRaisesRegex(ProviderError, "valid MIME type"):
            provider.transcribe(part)
        urlopen.assert_not_called()

    def test_openai_transcription_filename_cannot_inject_headers(self) -> None:
        provider = OpenAIProvider(api_key="test-key")
        part = ContentPart(Modality.AUDIO, mime_type="audio/wav", data_b64="YXVkaW8=", filename='voice"\r\nX-Injected: yes.wav')
        class Response:
            def __enter__(self): return self
            def __exit__(self, *_args): return False
            def read(self): return b'{"text":"transcribed"}'
        with patch("ycskills.providers.urllib.request.urlopen", return_value=Response()) as urlopen:
            self.assertEqual(provider.transcribe(part), "transcribed")
        body = urlopen.call_args.args[0].data.decode("utf-8", errors="ignore")
        self.assertNotIn("\r\nX-Injected:", body)
        self.assertIn('filename="voice_X-Injected__yes.wav"', body)


if __name__ == "__main__":
    unittest.main()
