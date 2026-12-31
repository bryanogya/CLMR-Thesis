# Simulation Configuration Reconciliation

Verified from `config/controller_interface.yaml` and the controller interface:

- Physics timestep: `0.004166666666666667 s` (240 Hz).
- Controller period: `0.1 s` (10 Hz), 24 physics steps per update.
- Solver iterations: `100`.
- Gravity: `-9.81 m/s^2`.
- Wheel radius: `0.034 m`.
- Wheelbase: `0.269991013786415 m`.
- Front track: `0.2139211485887 m`.
- Rear track: `0.203848939372 m`.
- Kingpin spacing: `0.1794219977887 m`.
- Arena: `assets/arena/arena_uji.urdf`.

The runtime uses active steering position commands, passive front-wheel rotation, and rear-wheel velocity commands. Friction and actuator parameters are simulation assumptions; they are not presented as physical calibration results. The bicycle equations in Chapter II remain the controller design model, while PyBullet provides the multibody plant.
