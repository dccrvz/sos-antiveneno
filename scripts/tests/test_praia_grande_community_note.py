from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
COMMUNITY_NOTES = ROOT / "data" / "community_notes.json"
HOSPITALS = ROOT / "app" / "hospitals.json"
CNES = "2716097"


def test_praia_grande_note_is_dated_and_conservative():
    notes = json.loads(COMMUNITY_NOTES.read_text(encoding="utf-8"))["notes"]
    note = notes[CNES][0]

    assert note["category"] == "wrong_unit"
    assert note["reported_at"] == "2026-12-06"
    assert "Pronto-Socorro próximo" in note["public_summary"]
    assert "não confirmada oficialmente" in note["public_summary"]
    assert "(13) 3476 4435" in note["public_summary"]


def test_praia_grande_generated_record_keeps_official_fields_and_adds_note():
    hospitals = json.loads(HOSPITALS.read_text(encoding="utf-8"))
    hospital = next(h for h in hospitals if h.get("cnes") == CNES)
    notes = json.loads(COMMUNITY_NOTES.read_text(encoding="utf-8"))["notes"]

    assert hospital["hospital_name"] == "Complexo Hospitalar Irmã Dulce"
    assert hospital["address"] == "Rua Dair Borges, 550 - Boqueirão"
    assert hospital["phones"] == ["(13) 3476 4435"]
    assert "Escorpiônico" in hospital["antivenoms"]
    assert hospital["community_notes"] == notes[CNES]
