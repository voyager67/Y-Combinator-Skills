from __future__ import annotations

import unittest

from ycskills.models import ContentPart, Modality
from ycskills.modality import route_parts
from ycskills.providers import ProviderError


class ModalityTests(unittest.TestCase):
    def test_transcript_only_audio_is_text_even_for_audio_capable_models(self) -> None:
        routed = route_parts(
            (ContentPart(Modality.AUDIO, transcript="The team needs to test checkout.", filename="notes.wav"),),
            frozenset({Modality.TEXT, Modality.AUDIO}),
        )
        self.assertEqual(routed[0].modality, Modality.TEXT)
        self.assertIn("test checkout", routed[0].text or "")

    def test_unsupported_audio_uses_supplied_transcript(self) -> None:
        part = ContentPart(Modality.AUDIO, mime_type="audio/mpeg", transcript="The user describes a missed appointment.")
        routed = route_parts((part,), frozenset({Modality.TEXT}))
        self.assertEqual(routed[0].modality, Modality.TEXT)
        self.assertIn("missed appointment", routed[0].text or "")

    def test_unsupported_image_uses_explicit_description(self) -> None:
        part = ContentPart(Modality.IMAGE, mime_type="image/png", data_b64="aGVsbG8=", description="A simple bar chart.")
        routed = route_parts((part,), frozenset({Modality.TEXT}))
        self.assertIn("bar chart", routed[0].text or "")

    def test_unsupported_image_without_description_fails_clearly(self) -> None:
        part = ContentPart(Modality.IMAGE, mime_type="image/png", data_b64="aGVsbG8=")
        with self.assertRaises(ProviderError):
            route_parts((part,), frozenset({Modality.TEXT}))


if __name__ == "__main__":
    unittest.main()
