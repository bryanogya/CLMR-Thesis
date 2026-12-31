# Metric Reconciliation

- Final position error remains the Euclidean error of the rear-axle reference point.
- Final orientation error remains the absolute wrapped angular difference.
- Original precision settling time remains position-only with the 0.01 m simulation tolerance and persistence through the recorded endpoint.
- Supplementary acceptance-based combined pose settling time is distinct and uses simultaneous 0.10 m and 5-degree conditions over recorded samples, including the terminal hold where available.
- The former lateral oscillation label is reconciled as Deviasi Lateral Maksimum. Its existing perpendicular-distance quantity is preserved, but it is not a direct oscillation or stability measure.
- Longitudinal acceleration, angular acceleration, and jerk remain motion-quality indicators, not standalone proofs of stability.
- The path-length ratio convention remains subject to the previously documented evaluator/thesis reconciliation; no historical value was changed here.
- Geometric containment and sampled clearance remain distinct from historical physical collision status and from pose acceptance.
