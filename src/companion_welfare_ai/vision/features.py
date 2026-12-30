from __future__ import annotations

import math
from typing import Any


def mean_keypoint_speed(
    previous: list[dict[str, Any]],
    current: list[dict[str, Any]],
    elapsed_sec: float,
) -> float | None:
    """Mean pixel displacement per second for matching reliable landmarks.

    Return None when no usable pair exists. Coordinates must use the same
    frame coordinate system. This value is not a behaviour classification.
    """
    if not math.isfinite(elapsed_sec) or elapsed_sec <= 0:
        raise ValueError("elapsed_sec must be finite and positive")

    def usable(points: list[dict[str, Any]]) -> dict[int, tuple[float, float]]:
        result = {}
        for point in points:
            if not point.get("reliable", False):
                continue
            index, x, y = point.get("index"), point.get("x"), point.get("y")
            if isinstance(index, int) and isinstance(x, (int, float)) and isinstance(y, (int, float)):
                if math.isfinite(x) and math.isfinite(y):
                    result[index] = (float(x), float(y))
        return result

    a, b = usable(previous), usable(current)
    distances = [math.dist(a[index], b[index]) for index in a.keys() & b.keys()]
    return sum(distances) / len(distances) / elapsed_sec if distances else None
