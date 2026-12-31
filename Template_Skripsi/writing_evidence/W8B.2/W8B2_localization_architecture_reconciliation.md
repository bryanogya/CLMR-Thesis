# Localization Architecture Reconciliation

The approved physical architecture uses a fixed overhead camera and ArUco markers. Camera calibration uses the documented chessboard procedure, followed by distortion correction and pose estimation. The marker pose must be transformed to the global arena frame and then to the rear-axle reference using the verified marker mounting transform.

The simulation evaluation does not use camera images, ArUco detections, communication latency, marker-loss behavior, encoder data, or odometry. It uses the simulator state. Therefore, simulation state feedback and physical localization are separate methodological layers.

No claim of experimentally validated localization accuracy, latency, or marker-loss recovery is made in Chapter III. Marker-loss handling remains a physical implementation dependency.
