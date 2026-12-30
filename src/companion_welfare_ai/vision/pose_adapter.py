from __future__ import annotations

from pathlib import Path
from typing import Any

import cv2
import numpy as np
import onnxruntime as ort

from companion_welfare_ai.vision.schemas import (
    BoundingBox,
    PoseEstimate,
    PoseKeypoint,
)


MODEL_ID = "usyd-community/vitpose-plus-base"
DATASET_NAME = "AP-10K"
DATASET_INDEX = 3

INPUT_WIDTH = 192
INPUT_HEIGHT = 256
EXPECTED_KEYPOINTS = 17

IMAGE_MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)
IMAGE_STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)


class OnnxPoseAdapter:
    """Run ViTPose++ AP-10K inference through ONNX Runtime."""

    def __init__(
        self,
        model_path: str | Path | None = None,
        *,
        model_version: str = "unrecorded",
        confidence_threshold: float = 0.2,
    ) -> None:
        repo_root = Path(__file__).resolve().parents[3]

        if model_path is None:
            model_path = (
                repo_root
                / "ml"
                / "models"
                / "vitpose_ap10k"
                / "vitpose_plus_base.onnx"
            )

        self.model_path = Path(model_path)

        if not self.model_path.is_file():
            raise FileNotFoundError(
                f"ONNX model was not found: {self.model_path}. "
                "Place vitpose_plus_base.onnx in "
                "ml/models/vitpose_ap10k/."
            )

        if not 0.0 <= confidence_threshold <= 1.0:
            raise ValueError(
                "confidence_threshold must be between 0 and 1."
            )

        available_providers = ort.get_available_providers()

        if "CUDAExecutionProvider" in available_providers:
            providers = [
                "CUDAExecutionProvider",
                "CPUExecutionProvider",
            ]
        else:
            providers = ["CPUExecutionProvider"]

        self.session = ort.InferenceSession(
            str(self.model_path),
            providers=providers,
        )
        self.input_name = self.session.get_inputs()[0].name
        self.output_name = self.session.get_outputs()[0].name
        self.providers = tuple(self.session.get_providers())
        self.model_version = model_version
        self.confidence_threshold = confidence_threshold

    def estimate(
        self,
        frame_bgr: np.ndarray,
        bbox: BoundingBox,
    ) -> PoseEstimate:
        """Estimate keypoints inside the supplied bounding box."""

        if not isinstance(frame_bgr, np.ndarray):
            raise TypeError("frame_bgr must be a NumPy array.")

        if frame_bgr.ndim != 3 or frame_bgr.shape[2] != 3:
            raise ValueError(
                "Expected a color frame with shape (height, width, 3)."
            )

        if frame_bgr.dtype != np.uint8:
            raise ValueError("Expected an 8-bit uint8 frame.")

        bbox.validate()

        frame_height, frame_width = frame_bgr.shape[:2]
        if (
            frame_width == 0 or frame_height == 0
            or bbox.right <= 0 or bbox.bottom <= 0
            or bbox.left >= frame_width or bbox.top >= frame_height
        ):
            raise ValueError("Bounding box does not overlap the video frame.")


        left = max(
            0,
            min(frame_width - 1, int(np.floor(bbox.left))),
        )
        top = max(
            0,
            min(frame_height - 1, int(np.floor(bbox.top))),
        )
        right = max(
            0,
            min(frame_width, int(np.ceil(bbox.right))),
        )
        bottom = max(
            0,
            min(frame_height, int(np.ceil(bbox.bottom))),
        )

        if right <= left or bottom <= top:
            raise ValueError(
                "Bounding box does not overlap the video frame."
            )

        crop = frame_bgr[top:bottom, left:right]

        if crop.size == 0:
            raise ValueError("The dog crop is empty.")

        input_tensor = self._preprocess(crop)

        outputs = self.session.run(
            [self.output_name],
            {self.input_name: input_tensor},
        )
        heatmaps = np.asarray(outputs[0])

        if (
            heatmaps.ndim != 4
            or heatmaps.shape[0] != 1
            or heatmaps.shape[1] != EXPECTED_KEYPOINTS
        ):
            raise RuntimeError(
                "Unexpected ONNX output shape. "
                f"Expected (1, {EXPECTED_KEYPOINTS}, height, width), "
                f"received {heatmaps.shape}."
            )

        if not np.isfinite(heatmaps).all():
            raise RuntimeError(
                "The ONNX model returned NaN or infinite values."
            )

        heatmap_height, heatmap_width = heatmaps.shape[2:]
        keypoints: list[PoseKeypoint] = []
        low_confidence_count = 0

        for index in range(EXPECTED_KEYPOINTS):
            heatmap = heatmaps[0, index]
            flat_index = int(np.argmax(heatmap))
            row, column = np.unravel_index(
                flat_index,
                heatmap.shape,
            )

            confidence = float(
                np.clip(heatmap[row, column], 0.0, 1.0)
            )
            reliable = confidence >= self.confidence_threshold

            if reliable:
                x = left + (
                    (float(column) + 0.5)
                    * crop.shape[1]
                    / heatmap_width
                )
                y = top + (
                    (float(row) + 0.5)
                    * crop.shape[0]
                    / heatmap_height
                )
                x = float(np.clip(x, left, right - 1))
                y = float(np.clip(y, top, bottom - 1))
            else:
                x = None
                y = None
                low_confidence_count += 1

            keypoints.append(
                PoseKeypoint(
                    index=index,
                    x=x,
                    y=y,
                    confidence=confidence,
                    reliable=reliable,
                )
            )

        warnings: list[str] = []

        if low_confidence_count:
            warnings.append(
                f"{low_confidence_count} keypoints were below the "
                f"{self.confidence_threshold:.2f} confidence threshold."
            )

        if self.model_version == "unrecorded":
            warnings.append(
                "The ONNX model revision has not been recorded."
            )

        metadata: dict[str, str | int | float] = {
            "model_file": self.model_path.name,
            "input_width": INPUT_WIDTH,
            "input_height": INPUT_HEIGHT,
            "dataset": DATASET_NAME,
            "dataset_index": DATASET_INDEX,
            "confidence_threshold": self.confidence_threshold,
            "runtime_providers": ", ".join(self.providers),
            "input_color": "RGB",
            "input_normalization": "ImageNet mean/std",
        }

        return PoseEstimate(
            keypoints=tuple(keypoints),
            bbox=BoundingBox(
                left=float(left),
                top=float(top),
                right=float(right),
                bottom=float(bottom),
            ),
            model_id=MODEL_ID,
            model_version=self.model_version,
            metadata=metadata,
            warnings=tuple(warnings),
        )

    def estimate_pose(
        self,
        frame_bgr: np.ndarray,
    ) -> dict[str, Any]:
        """Implement the PosePort method used by the application service."""

        if frame_bgr is None or frame_bgr.size == 0:
            raise ValueError("Input frame must not be empty.")

        height, width = frame_bgr.shape[:2]

        # The application currently provides no dog bounding box.
        # Use the full frame until a crop is supplied.
        result = self.estimate(
            frame_bgr,
            BoundingBox(
                left=0,
                top=0,
                right=width,
                bottom=height,
            ),
        )

        warnings = list(result.warnings)
        warnings.append(
            "No dog crop was provided; pose estimation used the full frame."
        )

        return {
            "width": width,
            "height": height,
            "mean_intensity": float(np.mean(frame_bgr)),
            "keypoints": [
                {
                    "index": point.index,
                    "x": point.x,
                    "y": point.y,
                    "confidence": point.confidence,
                    "reliable": point.reliable,
                }
                for point in result.keypoints
            ],
            "model_id": result.model_id,
            "model_version": result.model_version,
            "metadata": result.metadata,
            "warnings": warnings,
        }

    @staticmethod
    def _preprocess(crop_bgr: np.ndarray) -> np.ndarray:
        """Convert a BGR crop to normalized NCHW model input."""

        crop_rgb = cv2.cvtColor(crop_bgr, cv2.COLOR_BGR2RGB)
        resized = cv2.resize(
            crop_rgb,
            (INPUT_WIDTH, INPUT_HEIGHT),
            interpolation=cv2.INTER_LINEAR,
        )

        image = resized.astype(np.float32) / 255.0
        image = (image - IMAGE_MEAN) / IMAGE_STD

        return np.ascontiguousarray(
            image.transpose(2, 0, 1)[None, ...]
        )