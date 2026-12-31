# Localization Consistency Audit

The physical architecture is overhead camera plus ArUco marker and marker-to-rear-axle transformation. Wheel encoders, wheel odometry, and odometry-based sensor fusion are not part of the implemented physical architecture.

Monte Carlo results use simulator-provided rigid-body state and do not validate camera calibration, marker detection, marker loss, latency, or physical pose uncertainty. Chapter I and Chapter IV wording was corrected to preserve this distinction.

