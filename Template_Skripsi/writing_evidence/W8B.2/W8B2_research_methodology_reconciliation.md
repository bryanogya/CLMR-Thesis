# Research Methodology Reconciliation

## Research design

The chapter now separates completed simulation evaluation from planned physical evaluation. The final evidence is simulation-only: 240 valid controller executions, 120 paired initial conditions, and a common multibody simulation interface. Physical ArUco localization, communication, actuator calibration, and hardware experiments remain future validation activities.

## Robot and simulation representation

The bicycle model is the controller-design abstraction. The simulation plant is the CAD-derived multibody URDF. The controller reference is the rear-axle midpoint, not the center of mass. The simulation uses verified CAD/URDF dimensions and does not present them as physical measurements.

## Localization

The physical architecture is overhead-camera ArUco localization. Wheel encoders, wheel odometry, and odometry-based sensor fusion are not part of the approved architecture. PyBullet state feedback is used only for simulation evaluation.

## Controller and strategy

The final gains, goals, 0.15 m distance transition, precision/acceptance termination branches, and two-second hold are documented. Pole matching is described as local eigenvalue matching, not nonlinear equivalence.

## Monte Carlo design

The methodology records LEFT/RIGHT sides, six nominal orientation offsets, ten paired trials per group, 120 paired initial conditions, and 240 valid executions. Accepted initial conditions are conditioned by geometric-feasibility rejection sampling and must not be described as unrestricted independent uniform samples.

## Evaluation

The chapter distinguishes the original position-only precision settling definition, the supplementary combined pose settling metric, maximum lateral deviation, motion-quality derivatives, path ratio, pose success, and geometric success. Maximum lateral deviation is not a direct oscillation measure.
