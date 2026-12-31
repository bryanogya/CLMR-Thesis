# Mathematical Verification

## Kinematics and coordinates

The manuscript uses the rear-axle midpoint as the reference point and the global arena frame for `(x,y,theta)`. The bicycle model is

\[\dot{x}=v\cos\theta,\quad \dot{y}=v\sin\theta,\quad \dot{\theta}=\frac{v}{L}\tan\delta_v.\]

The nonholonomic constraint is equivalent to `-dot{x} sin(theta) + dot{y} cos(theta) = 0`. Forward and reverse motion are represented by the signed longitudinal velocity; no odometry or wheel encoders were introduced into the physical localization architecture.

## Polar errors and DLM

The recovered definitions are `rho=sqrt(x_e^2+y_e^2)`, `alpha=wrap(atan2(y_e,x_e)-theta_e)`, and `beta=wrap(-theta_e-alpha)`. For `rho>0`, the verified dynamics are `rho_dot=-v cos(alpha)`, `alpha_dot=v sin(alpha)/rho-omega`, and `beta_dot=-v sin(alpha)/rho`.

With `g(alpha)=sin(alpha)cos(alpha)/alpha` and `g(0)=1`, the DLM law is `v=k_rho rho cos(alpha)` and `omega=k_alpha alpha+k_rho g(alpha)(alpha-k_beta beta)`. The candidate `V=0.5 rho^2+0.5 alpha^2+0.5 k_beta beta^2` gives `V_dot=-k_rho rho^2 cos^2(alpha)-k_alpha alpha^2 <= 0`. The result is negative semidefinite and is restricted to the ideal continuous polar analysis; it does not automatically cover saturation, sampling, waypoint switching, or the multibody plant.

## BSC and local linearization

The verified auxiliary error is `z=alpha-k_beta,B beta`. The ideal closed-loop equations are `beta_dot=-k_rho,B g(alpha)(z+k_beta,B beta)` and `z_dot=-k_z z+k_rho,B g(alpha) beta`. For state order `(beta,z)`, the local matrix is

\[A_{BSC}=\begin{bmatrix}-k_{rho,B}k_{beta,B}&-k_{rho,B}\\ k_{rho,B}&-k_z\end{bmatrix}.\]

The associated Lyapunov derivative is negative semidefinite on the stated local domain `|alpha|<pi/2`; domain invariance is an assumption/condition, not a global conclusion.

## Pole matching

For the final gains, both DLM and BSC reduce locally to `s^2+3.4s+0.79625`, with poles `-3.146979612848778` and `-0.2530203871512218`. The radial pole is `-0.350`. The natural frequency is `0.8923284148787373 rad/s`, and the damping ratio is `1.9051281699137879`. Coefficient residuals are `1.11e-16` for DLM and `5.55e-16` for BSC. These values establish local eigenvalue matching only, not equality of nonlinear vector fields, eigenvectors, trajectories, saturation behavior, or physical performance.

## Steering and metrics

The manuscript distinguishes virtual bicycle steering, wheel steering, mechanical limits, curvature realization, and requested versus realized yaw rate. The near-zero conversion floor is `1e-4 m/s`. The lateral metric is correctly named Deviasi Lateral Maksimum / Maximum Lateral Deviation and is not presented as a direct oscillation or stability measurement.
