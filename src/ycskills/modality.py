"""Capability-aware media detection and explicit fallback handling."""

from __future__ import annotations

import base64
import mimetypes
from pathlib import Path
from typing import Protocol

from .models import ContentPart, Modality
from .providers import ProviderError

MAX_FILE_BYTES = 25_000_000
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
AUDIO_EXTENSIONS = {".mp3", ".wav", ".ogg", ".m4a", ".flac", ".mp4", ".webm", ".mpeg", ".mpga"}


class Transcriber(Protocol):
    def transcribe(self, part: ContentPart) -> str: ...


def load_media(path: Path, *, max_bytes: int = MAX_FILE_BYTES, description: str | None = None) -> ContentPart:
    if not path.is_file():
        raise FileNotFoundError(f"Media file does not exist: {path}")
    size = path.stat().st_size
    if size > max_bytes:
        raise ValueError(f"{path.name} is {size} bytes; the configured limit is {max_bytes} bytes.")
    extension = path.suffix.lower()
    if extension == ".pdf":
        modality = Modality.PDF
        mime_type = "application/pdf"
    elif extension in IMAGE_EXTENSIONS:
        modality = Modality.IMAGE
        mime_type = mimetypes.guess_type(path.name)[0] or "image/jpeg"
    elif extension in AUDIO_EXTENSIONS:
        modality = Modality.AUDIO
        mime_type = mimetypes.guess_type(path.name)[0] or "audio/mpeg"
    else:
        raise ValueError(f"Unsupported media extension '{extension}'. Supported: images, audio, and PDF.")
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    part = ContentPart(modality=modality, mime_type=mime_type, data_b64=encoded, filename=path.name, description=description)
    part.validate()
    return part


def route_parts(
    parts: tuple[ContentPart, ...],
    supported: frozenset[Modality],
    *,
    transcriber: Transcriber | None = None,
) -> tuple[ContentPart, ...]:
    routed: list[ContentPart] = []
    for part in parts:
        if part.modality is Modality.AUDIO and not part.data_b64 and part.transcript:
            routed.append(ContentPart.text_part(f"Audio transcript ({part.filename or 'audio'}):\n{part.transcript}"))
            continue
        if part.modality in supported:
            routed.append(part)
            continue
        if part.modality is Modality.AUDIO:
            transcript = part.transcript
            if not transcript and transcriber is not None:
                transcript = transcriber.transcribe(part)
            if transcript:
                routed.append(ContentPart.text_part(f"Audio transcript ({part.filename or 'audio'}):\n{transcript}"))
                continue
            raise ProviderError(
                "The selected model does not accept audio directly. Supply a transcript, select Gemini, "
                "or configure OPENAI_API_KEY for transcription fallback."
            )
        if part.modality is Modality.PDF:
            extracted = _extract_pdf_text(part)
            routed.append(ContentPart.text_part(f"Extracted PDF text ({part.filename or 'document.pdf'}):\n{extracted}"))
            continue
        if part.modality is Modality.IMAGE:
            if part.description:
                routed.append(ContentPart.text_part(f"Image description ({part.filename or 'image'}):\n{part.description}"))
                continue
            raise ProviderError(
                "The selected model does not accept images. Select a vision-capable model or provide an explicit image description."
            )
        raise ProviderError(f"Unsupported modality fallback for {part.modality.value}.")
    return tuple(routed)


def _extract_pdf_text(part: ContentPart) -> str:
    try:
        from pypdf import PdfReader  # type: ignore[import-not-found]
    except ImportError:
        raise ProviderError(
            "This provider does not accept PDFs and pypdf is not installed. Install `yc-startup-skills[pdf]` "
            "or select OpenAI, Anthropic, or Gemini for native PDF input."
        ) from None
    import io

    try:
        reader = PdfReader(io.BytesIO(part.bytes()))
        pages = [page.extract_text() or "" for page in reader.pages]
    except Exception as exc:  # pypdf raises several parser-specific exceptions
        raise ProviderError(f"Could not extract PDF text ({type(exc).__name__}).") from None
    text = "\n\n".join(page for page in pages if page.strip()).strip()
    if not text:
        raise ProviderError(
            "No extractable text was found in this PDF. It may be scanned; use a vision-capable PDF provider or OCR it separately."
        )
    return text
