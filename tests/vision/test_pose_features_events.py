from __future__ import annotations

import numpy as np
import pytest

from companion_welfare_ai.core.behavior_labels import BEHAVIOR_LABELS
from companion_welfare_ai.core.event_validation import validate_event
from companion_welfare_ai.vision.classifier import BehaviorClassifier
from companion_welfare_ai.vision.features import mean_keypoint_speed
from companion_welfare_ai.vision.pose_adapter import OnnxPoseAdapter
from companion_welfare_ai.vision.schemas import BoundingBox


class FixedSession:
    def __init__(self, heatmaps):
        self.heatmaps = heatmaps

    def run(self, outputs, inputs):
        assert inputs["pixels"].shape == (1, 3, 256, 192)
        return [self.heatmaps]


def adapter_with(heatmaps, threshold=0.2):
    adapter = OnnxPoseAdapter.__new__(OnnxPoseAdapter)
    adapter.session = FixedSession(heatmaps)
    adapter.input_name = "pixels"
    adapter.output_name = "heatmaps"
    adapter.providers = ("CPUExecutionProvider",)
    adapter.model_path = __import__("pathlib").Path("synthetic.onnx")
    adapter.model_version = "fixture"
    adapter.confidence_threshold = threshold
    return adapter


def test_decode_and_filter_fixed_heatmaps():
    heatmaps = np.zeros((1, 17, 64, 48), dtype=np.float32)
    heatmaps[0, 0, 10, 20] = 0.8
    heatmaps[0, 1, 3, 4] = 0.1
    frame = np.zeros((100, 120, 3), dtype=np.uint8)
    result = adapter_with(heatmaps).estimate(frame, BoundingBox(10, 20, 106, 84))
    assert len(result.keypoints) == 17
    assert result.keypoints[0].x == pytest.approx(51)
    assert result.keypoints[0].y == pytest.approx(30.5)
    assert result.keypoints[0].confidence == pytest.approx(0.8)
    assert result.keypoints[0].reliable
    assert result.keypoints[1].x is None
    assert result.keypoints[1].y is None
    assert not result.keypoints[1].reliable
    assert result.warnings


@pytest.mark.parametrize("heatmaps", [
    np.zeros((17, 64, 48), dtype=np.float32),
    np.zeros((1, 16, 64, 48), dtype=np.float32),
    np.full((1, 17, 64, 48), np.nan, dtype=np.float32),
])
def test_invalid_heatmaps_rejected(heatmaps):
    with pytest.raises(RuntimeError):
        adapter_with(heatmaps).estimate(
            np.zeros((32, 32, 3), dtype=np.uint8), BoundingBox(0, 0, 32, 32)
        )


def test_invalid_frame_and_crop_rejected():
    adapter = adapter_with(np.zeros((1, 17, 64, 48)))
    with pytest.raises(ValueError):
        adapter.estimate(np.zeros((32, 32), dtype=np.uint8), BoundingBox(0, 0, 32, 32))
    with pytest.raises(ValueError):
        adapter.estimate(np.zeros((32, 32, 3), dtype=np.uint8), BoundingBox(40, 40, 50, 50))


def test_temporal_speed_uses_matching_reliable_points():
    a = [{"index": 0, "x": 1, "y": 2, "reliable": True},
         {"index": 1, "x": None, "y": None, "reliable": False}]
    b = [{"index": 0, "x": 4, "y": 6, "reliable": True},
         {"index": 2, "x": 7, "y": 9, "reliable": True}]
    assert mean_keypoint_speed(a, b, 0.5) == pytest.approx(10)
    assert mean_keypoint_speed(a, [], 0.5) is None
    with pytest.raises(ValueError):
        mean_keypoint_speed(a, b, 0)


@pytest.mark.parametrize("start,end,confidence", [
    (-1, 1, 0.5), (1, 1, 0.5), (2, 1, 0.5), (0, 1, -0.1),
    (0, 1, 1.1), (0, 1, float("nan")), (0, float("inf"), 0.5),
])
def test_invalid_event_values_rejected(start, end, confidence):
    with pytest.raises(ValueError):
        validate_event("RESTING", start, end, confidence, None)


def test_classifier_output_follows_versioned_schema():
    classifier = BehaviorClassifier()
    assert classifier.predict_events([], [], 5) == []
    for event in classifier.predict_events([object(), object()], [], 5):
        assert event["label"] in BEHAVIOR_LABELS
        validate_event(event["label"], event["start_sec"], event["end_sec"],
                       event["confidence"], event["reason_code"])


def test_unknown_label_and_missing_reason_rejected():
    with pytest.raises(ValueError):
        validate_event("UNKNOWN", 0, 1, 0.5, None)
    with pytest.raises(ValueError):
        validate_event("UNCERTAIN", 0, 1, 0.5, None)
