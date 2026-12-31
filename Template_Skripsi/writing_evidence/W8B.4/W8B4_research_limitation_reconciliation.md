# Research-Limitation Reconciliation

The limitations now distinguish the ideal bicycle model from the CAD-derived multibody simulation. The study is limited to an indoor arena, perpendicular parking, one robot/slot configuration, two waypoints, feasible sampled initial poses, and DLM/BSC comparison.

The physical architecture is overhead-camera ArUco without wheel encoders, wheel odometry, or odometry fusion. Sensor accuracy, marker loss, latency, actuator calibration, and physical collision behavior remain unvalidated. The phrase “without slip” applies to the ideal kinematic derivation, not to every contact behavior of the multibody simulator.

