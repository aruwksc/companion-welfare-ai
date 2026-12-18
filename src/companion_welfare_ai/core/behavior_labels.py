from __future__ import annotations

from enum import StrEnum


BEHAVIOUR_LABEL_SET_VERSION = "1.0.0"


class BehaviorLabel(StrEnum):
    RESTING = "RESTING"
    LOCOMOTION = "LOCOMOTION"
    PLAY = "PLAY"
    FEEDING_DRINKING = "FEEDING_DRINKING"
    REPETITIVE_MOVEMENT = "REPETITIVE_MOVEMENT"
    OTHER = "OTHER"
    UNCERTAIN = "UNCERTAIN"


class BehaviorReasonCode(StrEnum):
    OCCLUDED = "OCCLUDED"
    LOW_RESOLUTION = "LOW_RESOLUTION"
    OUT_OF_FRAME = "OUT_OF_FRAME"
    MULTIPLE_DOGS = "MULTIPLE_DOGS"
    AMBIGUOUS_ACTION = "AMBIGUOUS_ACTION"


BEHAVIOR_LABELS = tuple(label.value for label in BehaviorLabel)
BEHAVIOR_REASON_CODES = tuple(reason.value for reason in BehaviorReasonCode)

# Legacy heuristic labels did not establish dog-specific behavior and are mapped conservatively.
LEGACY_LABEL_MAP: dict[str, tuple[BehaviorLabel, BehaviorReasonCode | None]] = {
    "active_movement": (BehaviorLabel.UNCERTAIN, BehaviorReasonCode.AMBIGUOUS_ACTION),
    "resting_or_low_motion": (BehaviorLabel.UNCERTAIN, BehaviorReasonCode.AMBIGUOUS_ACTION),
    "head_shake": (BehaviorLabel.OTHER, None),
}


def normalize_behavior_label(value: str | BehaviorLabel) -> BehaviorLabel:
    if isinstance(value, BehaviorLabel):
        return value

    raw_value = value.strip()
    legacy = LEGACY_LABEL_MAP.get(raw_value.casefold())
    if legacy is not None:
        return legacy[0]

    try:
        return BehaviorLabel(raw_value.upper())
    except ValueError as exc:
        allowed = ", ".join(BEHAVIOR_LABELS)
        raise ValueError(
            f"Unsupported behaviour label {value!r}. Use one of: {allowed}."
        ) from exc


def legacy_reason_code(value: str) -> BehaviorReasonCode | None:
    legacy = LEGACY_LABEL_MAP.get(value.strip().casefold())
    return legacy[1] if legacy is not None else None


def validate_reason_code(
    label: BehaviorLabel,
    reason_code: str | BehaviorReasonCode | None,
) -> BehaviorReasonCode | None:
    if reason_code is None or not str(reason_code).strip():
        if label is BehaviorLabel.UNCERTAIN:
            raise ValueError("UNCERTAIN events require a reason code.")
        return None

    try:
        parsed_reason = (
            reason_code
            if isinstance(reason_code, BehaviorReasonCode)
            else BehaviorReasonCode(str(reason_code).strip().upper())
        )
    except ValueError as exc:
        allowed = ", ".join(BEHAVIOR_REASON_CODES)
        raise ValueError(
            f"Unsupported reason code {reason_code!r}. Use one of: {allowed}."
        ) from exc

    if label is not BehaviorLabel.UNCERTAIN:
        raise ValueError("Reason codes can only be set for UNCERTAIN events.")

    return parsed_reason
