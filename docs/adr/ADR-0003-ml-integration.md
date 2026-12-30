# ADR-0003: ML integration

- Author: CWA-40 project team
- Recorded: 2026-12-30
- Status: Proposed for formal approval. The technology comparison records the prototype selection. Approval date and reviewer are not recorded.
- Supporting PR and commit: pending review and merge of CWA-40.
- Decision context: [Technology comparison](../ml/technology-comparison.md), [requirements](../requirements.md), [architecture](../architecture.md).

## Context

The application must keep video local and return reviewable events (SYS-01 to SYS-04). The current UI calls the application service, which invokes pose and behaviour adapters in the application process. A separate worker remains the selected architecture direction for the next integration step.

## Alternatives and criteria

| Option | Fit | Cost or limitation |
| --- | --- | --- |
| In-process calls | Simple and already used by the prototype | Inference can block the UI or affect its process |
| Separate local worker | Local data flow and isolation of runtime failures | Requires process lifecycle, cancellation and a versioned contract |
| Loopback HTTP service | Familiar request and response interface | Adds service lifecycle and port management |

Criteria are privacy, interface stability, failure isolation and implementation effort. The team has implemented Python ports and ONNX adapter calls. No worker implementation or worker benchmark is evidenced here.

## Decision

Use a separate local ML worker with a versioned contract as the target design. Pass local media references and settings. Return schema version, model identity and version, event labels, intervals, confidence and warnings. Keep persistence in the application repository. Use ONNX Runtime for the first pose adapter.

## Consequences

The current in-process path remains until the worker and its lifecycle are implemented. Verify local-only processing, failure handling and event compatibility on the worker path before marking it integrated. Document contract changes and retain a way to substitute a fixed adapter for tests.
