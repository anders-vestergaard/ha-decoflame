"""Tests for the Decoflame translation files."""
from __future__ import annotations

import json
from pathlib import Path

from custom_components.decoflame.const import DOMAIN

INTEGRATION_DIR = Path(__file__).parent.parent / "custom_components" / DOMAIN


def _load(path: str) -> dict:
    return json.loads((INTEGRATION_DIR / path).read_text(encoding="utf-8"))


def test_english_translation_matches_strings() -> None:
    """Home Assistant shows en.json, so it must say what strings.json says."""
    assert _load("translations/en.json") == _load("strings.json")
