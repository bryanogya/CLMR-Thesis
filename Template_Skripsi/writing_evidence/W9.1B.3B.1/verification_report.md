# W9.1B.3B.1: CLMR kinematics and Ackermann geometry
Status: W9_1B3B1_COMPLETE_WITH_DOCUMENTED_LIMITATIONS

Date: 2027-01-02.

## Scope

This is the first thematic batch of B3B, not completion of W9.1B.3B as a whole. The baseline is W9.1B.2R corrected citation/claim snapshots and W9.1B.3A retrieved source registry. The scope is MAP-0001, MAP-0032–0034, and MAP-0037–0043 (11 mappings and 11 unique sources). This includes adjacent contextual/caption attribution, but excludes the separate control, parking literature performance, localization and experimental evaluation batches. No repository checkout, original current LaTeX or local images are mounted; the corrected snapshots expose only parts of the LaTeX. Check exact source files on the local machine before implementing any proposed change.

## Claim alignment results

- Directly supported: 1
- Supported with qualification: 3
- Partially supported: 3
- Not applicable (research scope decision): 1
- Unverified due to incomplete evidence: 3 (exact image attribution)

These are mapping-level outcomes, not a count of fully verified references or all atomic claims. Substantive relevant passages were inspected using web extraction. No claim was classified from metadata alone.

## Kinematic model: retain the existing equations

Gu (2017), section 3.1.1, Fig.3.1, pp.24–26, Eqs. (3.1)–(3.4), directly supports the rear-reference geometry, lateral constraint and yaw-rate equation. Source: https://s3-eu-west-1.amazonaws.com/pstorage-cmu-348901238291901/12254264/ImprovedTrajectoryPlanningforOnRoadSelfDrivingVehiclesVi.pdf#page=4

Shen et al. (2024), section 2.1, Fig.1 and Eqs.(1)–(3), expresses the same rear-axle kinematics discretely. Source: https://www.mdpi.com/2076-0825/13/10/399

Freire and Xu (2022), section II-A, p.11682, Fig.2, provides the rear-wheel position and steering conversion in an augmented model. Source: https://xu.me.wisc.edu/wp-content/uploads/sites/1196/2024/04/Optimal-Control-for-Kinematic-Bicycle-Model-With-Continuous-Time-Safety-Guarantees-A-Sequential-Second-Order-Cone-Programming-Approach.pdf#page=2

The observed thesis Eq. bicycle has:
- x_dot = v cos(theta)
- y_dot = v sin(theta)
- theta_dot = (v/L) tan(delta)

These are consistent under a planar ideal no-slip model, signed longitudinal rear-axle speed v, and equivalent front steering delta. Gu uses steering rate and acceleration as additional inputs for augmented state dynamics. That does not contradict the thesis kinematic subsystem.

The expected lateral constraint is -x_dot sin(theta) + y_dot cos(theta) = 0, equivalent up to sign to Gu Eq.(3.1). The body of the thesis equation was not present in the snapshot. Check it locally. This constraint forbids instantaneous sideways translation at the rear reference point; it does not forbid net lateral displacement via maneuvering, and it does not imply every rigid-body point has zero lateral velocity.

Ghosn et al. (2024 preprint v2), Table II and Eq.(1a–d), instead defines position and speed at the center of gravity, introducing beta. Source: https://arxiv.org/pdf/2306.04857. It supports the general virtual-wheel and speed/steering-input explanation, but the direct mathematical attribution of the rear-axle formulation should be Gu and/or Shen. Niu et al. likewise uses a center-of-gravity-based model in Eq.(15)–(16) and supplies an example of consensus control, not a general numerical proof of model accuracy: https://arxiv.org/pdf/2303.17584.

## Ackermann geometry: retain exact tangent formulas

Kang et al. (2025), section 2.1, Eqs.(1), (3), (4), explicitly treats conventional two-axle four-wheel turning as an introductory case: https://www.mdpi.com/2076-3417/15/2/800

Ma et al. (2019), section 2.3.2, Fig.3 and Eqs.(11)–(12), defines the ICR, kingpin spacing B, virtual steering angle and turning radius: https://www.mdpi.com/1424-8220/19/21/4816

For positive turn-radius magnitudes and a conventional corner with R>B/2:

- tan(alpha_i) = L/(R-B/2);
- tan(alpha_o) = L/(R+B/2);
- tan(alpha_c) = L/R.

Inner and equivalent relations are visible in the snapshot and correct. Outer equation label is visible but body is unavailable, so the expected formula is documented rather than claimed verified. The cotangent relation cot(alpha_c) = [cot(alpha_i)+cot(alpha_o)]/2 is exact for ideal geometry. The equivalent angle is not the arithmetic mean of physical angles. Actual steering linkage geometry may approximate this relation; do not claim exactness throughout travel unless measured.

Zhang et al. (2024), section 2.1, Fig.1 and Eqs.(1)–(6), discusses ideal rolling and sliding/friction but uses approximated angle relations and a four-wheel-driving chassis. It is partial support for the manuscript's mechanical argument, not direct proof of improved position-estimation accuracy. Source: https://www.mdpi.com/2075-1702/12/3/198. Recommend Ma/Kang for exact equations and a dedicated source for the effect of slip on odometry, or narrow the wording to possible model error.

## Important implementation consistency check (illustrative only)

Using previously reported nominal robot dimensions L=0.270 m and B=0.139 m, and **assuming** the physical inner wheel saturates at 30 degrees, ideal Ackermann geometry gives R=0.53715 m, virtual angle=26.68636 degrees and outer angle=23.99215 degrees.

If the controller instead commands virtual delta=30 degrees, ideal geometry gives R=0.46765 m and inner angle=34.14238 degrees. These two settings are not equivalent. This is an algebraic illustration, not a measurement, not a simulation and not a finding that the present controller is wrong. The conversation's previously measured outer angle (~23.24 degrees) is different from ideal nominal prediction; actual kingpin geometry, wheel angles and mechanism measurements must be checked locally if relevant. Do not change the saturation limit, CAD, controller or calibration without confirming what each implementation variable means. In the ideal model, omega=v tan(delta)/L; if v=0 and delta is bounded, omega=0. Converting omega/v into delta therefore needs explicit zero-speed handling in control implementation, to be examined in the next controller batch.

## Citation-scope repairs

- Lin2023 was mapped to the following CLMR-selection sentence. The actual context ends the preceding logistics sentence with its citation. Section 1 p.781 supports general industry and logistics use, not the full specific warehouse-operation description. Source: https://sensors.myu-group.co.jp/sm_pdf/SM3210.pdf#page=1. Scope and wording should be checked.
- Freire2022 also maps to the following Niu sentence. The prior sentence is the actual Freire citation context.
- JetsonHacks, Ma and Gu citations in MAP-0034, MAP-0038, MAP-0042 are caption citations. The candidate source figure/project was located but the three local images are unavailable; exact attribution and rights review remain pending for W9.2.
- Tamakloe2025 disclaimer is a scope decision. Publisher abstract was retrieved but PDF retrieval failed. No detailed comparison established. The technical assertion that Ackermann AMRs cannot turn in place is supported by Shen2024 independently.

## Handoff

Place this new directory at writing_evidence/W9.1B.3B.1/ in the local repository. Review claim_source_alignment.csv, equation_audit.csv, figure_attribution_queue.csv, findings_register.csv, steering_limit_illustration.csv and validation_summary.json. All corrections are proposals only. For the next thematic batch (Point Stabilization, DLM and stability), inspect the actual derivation, error coordinates, polar singularities, controller assumptions, convergence statements, steering saturation and switching logic. Keep the MRE/RMSE decisions from W8C.2E.2 untouched.

Input ZIP hashes remained unchanged. No Git working-tree checks were possible because repository is not mounted. No code changes, manuscript changes, bibliography changes, simulations, physical operation or LaTeX compilation performed.
