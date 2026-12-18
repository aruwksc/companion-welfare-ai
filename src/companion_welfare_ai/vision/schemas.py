from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

import numpy as np


@dataclass(frozen=True)
class BoundingBox:
    """Bounding box in original frame coordinates: left, top, right, bottom."""

    left: float
    top: float
    right: float
    bottom: float

    def validate(self) -> None:
        if self.right <= self.left or self.bottom <= self.top:
            raise ValueError("Bounding box must have positive width and height.")


@dataclass(frozen=True)
class PoseKeypoint:
    """A keypoint in original frame coordinates."""

    index: int
    x: float | None
    y: float | None
    confidence: float
    reliable: bool


@dataclass(frozen=True)
class PoseEstimate:
    """Pose output for one dog crop."""

    keypoints: tuple[PoseKeypoint, ...]
    bbox: BoundingBox
    model_id: str
    model_version: str
    metadata: dict[str, str | int | float]
    warnings: tuple[str, ...]


class PosePort(Protocol):
    """Interface used by the application to request pose estimation."""

    def estimate(
        self,
        frame_bgr: np.ndarray,
        bbox: BoundingBox,
    ) -> PoseEstimate:
        """Estimate pose for the dog inside bbox."""
        ...