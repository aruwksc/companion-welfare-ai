# Pre-Defense Release & Submission Summary (CWA-35)

## Release Overview
- **Project**: Companion Welfare AI (`companion-welfare-ai`)
- **Release Tag**: `v0.1.0-predefense`
- **Summary**: Desktop prototype foundation, local SQLite persistence, automated system test suite (`SYS-01`..`SYS-06`), and supporting research, requirements, UX prototype, and verification documentation.

## Delivered System & Architecture Highlights
- **Desktop Application (`PySide6`)**: Three-column workflow (`app/ui/main_window.py`) covering dog profile & explicit owner consent (`consent_given`), local video import and frame sampling with OpenCV, interactive timeline scrubbing, manual event annotation (`is_manual`), and live Markdown report preview/export.
- **Core Services & Local Storage (`SQLite`)**: Clean separation of domain models (`models.py`), ports (`ports.py`), SQLite repository (`repositories.py`), and service orchestration (`services.py`).
- **Safety & Non-Diagnostic Guardrails**: Enforced explicit consent before processing (`SYS-01`, `SYS-02`) and mandatory `NON_DIAGNOSTIC_NOTICE` across UI previews and exported reports (`SYS-06`).
- **Automated Verification (`PyTest`)**: End-to-end test suite (`tests/test_desktop_welfare_flow.py`) verifying `SYS-01` through `SYS-06` and `MainWindow` smoke checks.

## ML implementation status

The desktop window supplies OnnxPoseAdapter to the service. It uses the full frame if no dog crop is provided. The service default adapter returns mean brightness and an empty keypoint list. The behaviour classifier currently returns UNCERTAIN with AMBIGUOUS_ACTION for nonempty input. A validated behaviour classifier and evaluation on annotated dog videos remain pending.

The ONNX export smoke test checked numerical agreement on synthetic input. The 20-frame Colab comparison measured pipeline runtime and confidence. Neither establishes pose accuracy on home video. See [ONNX export](ml/onnx-export.md) and [model comparison](ml/model-comparison.md).

## Completed Documentation & Evidence Index
- **Proposal & Scope (`CWA-4`)**: `docs/project-proposal-and-scope.md`
- **Use Case Diagram & Flows (`CWA-23`)**: `docs/use-case-diagram.md`
- **UI Prototype & Scenarios S1–S4 (`CWA-25`)**: `docs/ui-prototype-scenarios.md`
- **Literature & Comparative Studies (`CWA-7`, `CWA-12`, `CWA-17`, `CWA-41`)**:
  - `docs/existing-systems-comparison.md` & `docs/evidence/CWA-17-comparison-verification.md`
  - `docs/canine-behaviour-literature-review.md`
  - `docs/welfare-temperament-comparison.md`
- **User Research, Consent & Recruitment (`CWA-5`, `CWA-9`, `CWA-14`, `CWA-15`, `CWA-21`, `CWA-38`)**:
  - `docs/consent-and-interview-guide.md`
  - `docs/interview-schedule-and-notes.md`
  - `docs/interview-hypothesis-synthesis.md`
  - `docs/dataset-recruitment-protocol.md`
- **End-to-End Walkthrough Evidence (`CWA-36`)**: `docs/evidence/CWA-36-e2e-walkthrough.md`