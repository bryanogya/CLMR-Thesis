# Path-Length Ratio Verification

Chapter II and `evaluation_v2.py` define the thesis ratio as:

\[
R_L = \frac{S_{ideal}}{S_{act}},
\]

where $S_{ideal}$ is the Euclidean distance from the measured initial rear-axle position to the fixed final target, and $S_{act}$ is the sum of successive recorded rear-axle displacements. The ratio is dimensionless and approaches one when the traveled path approaches the straight-line reference length.

The older `evaluation.py` function named `path_length_ratio` returns the inverse `S_act/S_ideal`, while `evaluation_v2.py` exposes both a thesis field and a legacy field. This is a confirmed naming/implementation discrepancy. Chapter III uses the final thesis convention and no historical result is recomputed or overwritten. Chapter II is protected in W8B.2; a future cross-chapter correction should reconcile the legacy field name explicitly.
