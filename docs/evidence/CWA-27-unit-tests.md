# CWA-27 Unit test evidence

## Recorded run

Base commit: 2a76a753563d75cb35922483f429d65262dd894c. Tests ran against the uncommitted working tree on Windows using the project virtual environment.

Commands and observed results

- `python -m pytest tests/vision -q`: 15 passed in 0.33 s.
- `python -m pytest -q`: 22 passed in 1.31 s.

## Coverage

Fixed synthetic heatmaps exercise decoding, confidence filtering, invalid output and invalid crops. Temporal speed tests use matching reliable points. Event checks cover invalid intervals, confidence, labels and uncertainty reasons. The classifier currently returns UNCERTAIN for nonempty input. No real model accuracy is measured.

## Tested file hashes

SHA-256 values for changed files at the time of the run. The evidence file itself is excluded.

- `src/companion_welfare_ai/core/services.py`: `7188b1a8d51d260abfb4abdf2386e2bb72995181fcfed1a069d500ecca6a30d9`
- `src/companion_welfare_ai/core/event_validation.py`: `3c719f67cd973d1ffb65e4beea44ba4b1a02b39954f9d7401c4fd5a95254cb0e`
- `src/companion_welfare_ai/vision/features.py`: `7299a57f5455764a2aa0864a80b0a0a1ab7bf02572ee78277ecb3064321475c1`
- `src/companion_welfare_ai/vision/pose_adapter.py`: `acc056fe493772248ec9025affec5c115ee771d16c490096bf1eb3f20f1562a7`
- `tests/vision/test_pose_features_events.py`: `548d20fb285357568a0eb92e10b12ae487491da7cbb1910844687e97ba2c37e8`

## Review

Link the reviewed PR and merge commit after merge.
