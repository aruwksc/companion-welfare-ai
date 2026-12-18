from __future__ import annotations

import sqlite3

import pytest

from companion_welfare_ai.core.behavior_labels import (
    BEHAVIOR_LABELS,
    BehaviorLabel,
    BehaviorReasonCode,
    normalize_behavior_label,
    validate_reason_code,
)
from companion_welfare_ai.core.repositories import WelfareRepository
from companion_welfare_ai.vision.classifier import BehaviorClassifier


def test_canonical_labels_and_legacy_mapping() -> None:
    assert BEHAVIOR_LABELS == (
        "RESTING", "LOCOMOTION", "PLAY", "FEEDING_DRINKING",
        "REPETITIVE_MOVEMENT", "OTHER", "UNCERTAIN",
    )
    assert normalize_behavior_label("active_movement") is BehaviorLabel.UNCERTAIN
    assert normalize_behavior_label("resting_or_low_motion") is BehaviorLabel.UNCERTAIN
    assert normalize_behavior_label("head_shake") is BehaviorLabel.OTHER
    with pytest.raises(ValueError):
        normalize_behavior_label("unknown")


def test_uncertain_requires_reason() -> None:
    with pytest.raises(ValueError):
        validate_reason_code(BehaviorLabel.UNCERTAIN, None)
    assert validate_reason_code(BehaviorLabel.UNCERTAIN, "occluded") is BehaviorReasonCode.OCCLUDED
    with pytest.raises(ValueError):
        validate_reason_code(BehaviorLabel.PLAY, "OCCLUDED")


def test_classifier_uses_canonical_fallback() -> None:
    events = BehaviorClassifier().predict_events([object()], [], 5.0)
    assert events[0]["label"] == "UNCERTAIN"
    assert events[0]["reason_code"] == "AMBIGUOUS_ACTION"
    assert events[0]["confidence"] == 0.0


def test_legacy_database_migration_preserves_original(tmp_path) -> None:
    path = tmp_path / "legacy.sqlite3"
    with sqlite3.connect(path) as conn:
        conn.execute(
            "CREATE TABLE behavior_events (id INTEGER PRIMARY KEY, session_id INTEGER, "
            "label TEXT, start_sec REAL, end_sec REAL, confidence REAL, is_manual INTEGER)"
        )
        conn.execute(
            "INSERT INTO behavior_events VALUES (1, 1, 'active_movement', 0, 1, 0.68, 0)"
        )
    WelfareRepository(path)
    with sqlite3.connect(path) as conn:
        row = conn.execute(
            "SELECT label, reason_code, legacy_label FROM behavior_events WHERE id = 1"
        ).fetchone()
    assert row == ("UNCERTAIN", "AMBIGUOUS_ACTION", "active_movement")
