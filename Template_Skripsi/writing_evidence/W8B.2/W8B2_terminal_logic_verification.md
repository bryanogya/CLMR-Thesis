# Terminal Logic Verification

The final configuration distinguishes:

1. Precision termination: Goal 2 active, position error within `0.01 m` and orientation error within `5 degrees`.
2. Thesis acceptance confirmation: Goal 2 active, position error within `0.10 m` and orientation error within `5 degrees` continuously for `1.0 s` of recorded controller time. The timer resets when the simultaneous condition is violated.
3. Terminal latch: once triggered, rear-wheel velocity commands are zero, the controller is not reactivated, the last steering command is retained by the implementation, and observations continue for a `2.0 s` hold.
4. Timeout: reaching the active-control limit before a valid terminal trigger is recorded as timeout and is not automatically treated as successful terminal hold.

The hold interval is a post-trigger observation interval and is distinguished from active control duration. Sampled acceptance does not imply continuous-time acceptance.
