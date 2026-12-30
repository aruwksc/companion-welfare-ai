# CWA-17 Comparison Verification

## Evidence reviewed

The comparison in [existing-systems-comparison.md](../existing-systems-comparison.md) cites vendor pages for product features and project documentation for research workflows. Sources were accessed on 30 December 2026. Vendor statements do not establish independent comparative performance.

| Claim | Evidence | Outcome |
| --- | --- | --- |
| Default service pose | `core/services.py`, `_DefaultPoseAdapter` | Stub returns frame dimensions, mean brightness and no keypoints. |
| Desktop pose path | `app/ui/main_window.py`, `vision/pose_adapter.py` | UI passes OnnxPoseAdapter. Without a crop it uses the full frame and emits a warning. Runtime requires the local model. |
| Behaviour classification | `vision/classifier.py` | Returns UNCERTAIN with AMBIGUOUS_ACTION for nonempty input. Validated classification remains pending. |
| Consent and persistence | `core/services.py`, `core/repositories.py` | Import and analysis check active consent. Records and copied videos are stored locally. |
| Model export | [ONNX export](../ml/onnx-export.md) | Random-input smoke test reported output shape (1,17,64,48) and a rounded maximum difference of 0.000000. This checks numerical agreement on that input. |
| Pilot runtime | [Model comparison](../ml/model-comparison.md) | Base 2.42 s and Large 4.90 s on the same 20 frames in Colab Tesla T4. Confidence is not accuracy. |
| Model accuracy | No annotated evaluation in the recorded pilot | Pending evaluation on independently labelled dog videos. |
| External comparison | [Sources and access dates](../existing-systems-comparison.md) | Feature descriptions are limited to the cited pages. No head-to-head test is recorded. |

## Review and traceability

CWA-17 updates the comparison and [submission summary](../pre-defense-submission-summary.md). Link the reviewed pull request and its merge commit here after review. Review and merge are pending.
