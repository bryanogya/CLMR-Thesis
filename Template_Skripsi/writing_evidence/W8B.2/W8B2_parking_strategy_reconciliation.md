# Parking Strategy Reconciliation

- Goal 1: `(1.25, 0.95, pi/2)` in the global arena frame.
- Goal 2: `(1.25, 1.10, pi/2)` in the global arena frame.
- Transition: distance condition `rho < 0.15 m` while Goal 1 is active.
- Controller period: `0.1 s`.
- Maximum linear speed: `0.25 m/s`.
- Active control timeout: `30 s`.
- Strategy: Goal 1 alignment followed by Goal 2 final stabilization.

The waypoint was selected from DLM development evidence and then shared by DLM and BSC. It is not claimed to be independently optimal for BSC or to guarantee geometric clearance.
