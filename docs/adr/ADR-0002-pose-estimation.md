# ADR-0002: Pose estimation

- Author: CWA-40 project team
- Recorded: 2026-12-30
- Status: Proposed for formal approval. The technology comparison records the prototype selection. Approval date and reviewer are not recorded.
- Supporting PR and commit: pending review and merge of CWA-40.
- Decision context: [Technology comparison](../ml/technology-comparison.md), [requirements](../requirements.md), [architecture](../architecture.md).

## Context

The desktop workflow needs animal keypoints from locally selected dog video (SYS-01, SYS-03). The team has run the ViTPose++ Base and Large pilot and exported Base to ONNX. See the [runtime comparison](../ml/model-comparison.md) and [export record](../ml/onnx-export.md).

## Alternatives and criteria

| Option | Fit | Cost or limitation |
| --- | --- | --- |
| ViTPose++ Base, AP-10K expert | 2.42 s for 20 frames on Colab Tesla T4; ONNX export recorded | No annotated accuracy estimate; target desktop speed remains unmeasured |
| ViTPose++ Large | 4.90 s on the same pilot | Higher confidence does not establish accuracy; greater measured runtime |
| DeepLabCut SuperAnimal | Animal landmarks and custom training workflow | No local benchmark; setup and model use terms need review |

Criteria are local inference, animal keypoint output, runtime, replaceability and team experience. The team has demonstrated Base export. Review source code, checkpoint and dataset terms separately before redistributing model files.

## Decision

Use ViTPose++ Base with the AP-10K expert through the ONNX adapter and PosePort for the prototype. Keep the exact checkpoint identity in result metadata. The UI supplies the adapter; the default service uses a stub when no adapter is provided.

## Consequences

The adapter can be replaced without changing the UI. The current desktop adapter uses the full frame when no crop is supplied. Evaluate annotated dog frames using PCK or OKS and record target-device runtime before making accuracy or deployment claims. Resolve checkpoint redistribution rights before packaging.
