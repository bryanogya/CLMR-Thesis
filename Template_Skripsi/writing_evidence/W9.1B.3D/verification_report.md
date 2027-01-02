# W9.1B.3D Read-Only Technical Verification

Status: **W9_1B3D_COMPLETE_WITH_DOCUMENTED_LIMITATIONS**

Eight P0 checks were inspected against the current thesis source, W9.1B.3A–C evidence, and read-only implementation files. No correction was applied.

## Confirmed findings

1. The inspected legacy integration path imports controllers with embedded gains that differ from the final gains used by the separate offline/final verification path. This is a path-specific implementation mismatch; it is not by itself proof that the authoritative 240 records used the wrong gains.
2. The inspected REAL ArUco tracker maps the marker center to arena coordinates and derives yaw from marker corners, but does not show an explicit marker-to-rear-axle offset transform. This conflicts with the methodological statement that the physical pose is transformed to the rear-axle reference.
3. Two metric paths coexist: `evaluation.py` returns actual/ideal path ratio, whereas `evaluation_v2.py` exposes the thesis-aligned ideal/actual ratio. Reported results require field-level lineage.

## Qualified conclusions

The Ackermann geometry distinctions, polar error definitions, BSC equations, no-odometry architecture, and Monte Carlo generation parameters are consistent with the inspected sources within their stated domains. Lyapunov derivatives are negative semidefinite and appropriately require invariance/domain qualifications; they do not establish global stability of the sampled saturated hybrid parking system.

Homography-to-elevated-marker parallax is recorded as a theoretical/physical validation risk, not a measured error. Legacy direct division by velocity is recorded as a path-specific risk because the shared interface contains a safeguard.

## Integrity and restrictions

Protected-file hashes are recorded in `protected_file_hashes.csv`. No manuscript, bibliography, production code, calibration/homography artifact, or historical evidence was modified. No simulation, PyBullet client, physical test, calibration, statistical test, or LaTeX compilation was executed. `git diff --check` passed.

All recommended corrections remain pending user approval.
