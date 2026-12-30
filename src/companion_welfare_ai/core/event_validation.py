from __future__ import annotations

import math

from companion_welfare_ai.core.behavior_labels import (
    BehaviorLabel,
    normalize_behavior_label,
    validate_reason_code,
)


def validate_event(
    label: str | BehaviorLabel,
    start_sec: float,
    end_sec: float,
    confidence: float,
    reason_code: str | None,
) -> None:
    """Validate the label, half-open interval and confidence of an event."""
    normalized = normalize_behavior_label(label)
    validate_reason_code(normalized, reason_code)
    if not all(math.isfinite(value) for value in (start_sec, end_sec, confidence)):
        raise ValueError("Event times and confidence must be finite.")
    if start_sec < 0 or end_sec <= start_sec:
        raise ValueError("Event interval must satisfy 0 <= start < end.")
    if not 0 <= confidence <= 1:
        raise ValueError("Event confidence must be between 0 and 1.")
