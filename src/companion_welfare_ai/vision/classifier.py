from __future__ import annotations

from typing import Any

from companion_welfare_ai.core.behavior_labels import (
    BEHAVIOUR_LABEL_SET_VERSION,
    BehaviorLabel,
    BehaviorReasonCode,
)


class BehaviorClassifier:
    """Return uncertain events when behaviour cannot be classified reliably."""

    model_version = f"label-set-{BEHAVIOUR_LABEL_SET_VERSION}-uncertain-fallback"

    def predict_events(
        self,
        frames: list[Any],
        poses: list[dict[str, Any]],
        fps: float,
    ) -> list[dict[str, Any]]:
        if not frames:
            return []

        safe_fps = fps if fps > 0 else 1.0
        duration_sec = max(0.5, round(len(frames) / safe_fps, 2))
        return [
            {
                "label": BehaviorLabel.UNCERTAIN.value,
                "reason_code": BehaviorReasonCode.AMBIGUOUS_ACTION.value,
                "start_sec": 0.0,
                "end_sec": duration_sec,
                "confidence": 0.0,
            }
        ]
