# W9.1B.3B.3 - Backstepping controller literature and mathematical audit

Status: `W9_1B3B3_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
Date: 2027-01-02 (Asia/Jakarta)

## Scope
11 citation-key mappings (10 historical claims, 5 cited sources), covering BSC-specific citations in Bab I and II: MAP-0008–0010, MAP-0019, MAP-0024, MAP-0029, MAP-0064–0068. Non-BSC keys in grouped claims remain in their own thematic scope. MAP-0039 (Zhang2024) was reviewed in B3B.1 and is not reclassified here. Four supplemental sources inspected. No changes to historical evidence or project files. Actual TeX, comparator Python, figures and run records are not present in this workspace; all implementation checks are conditional.

## Results
- SUPPORTED_WITH_QUALIFICATION: 3
- PARTIAL_SUPPORT_ABSTRACT: 5
- SUPPORTED_ABSTRACT_METHOD_ONLY: 1
- SUPPORTED: 1
- SOURCE_SCOPE_MISMATCH: 1

Four cited sources have relevant full-text material inspected; Hassani2020 has actual official abstract/outline only. Supplemental sources: Hassani2023, Arcak course notes, Mnif (full text), Ma2024 (abstract). Full text inspection is not blanket alignment and no access metadata counts as scientific support.

### 1. Hassani2020: official record now retrieved
In the live browser, IEEE Xplore showed the official title, Imen Hassani/Imen Maalej/Chokri Rekik, DOI, December 2020 conference, January 2021 indexing, abstract and section outline. Abstract confirms kinematic and dynamic control for trajectory tracking, BSC, Lyapunov stability, Euler–Lagrange dynamic model, GA optimization and simulations. PDF link explicitly denies access, and figure section requires sign-in. No withdrawal notice was displayed. The earlier secondary withdrawal signal is therefore unconfirmed, not disproven. Do not assert retraction or clearance without official evidence.

A separate 2023 article by Hassani and Rekik, DOI 10.31763/ijrcs.v3i4.1110, contains the exact narrative gains 6.58, 2.09, 1.3 (p.949). It is a different paper and cites the 2020 conference article. The indexed extraction of Table 2 gives after optimization 6.8, 2.34, 1.56 and before optimization 6.3, 2.18, 1.47, conflicting with narrative. Original table image was not available for visual verification (PDF screenshot failed); treat as potential internal discrepancy, not a confirmed typesetting error. The relative percentages in Table 2 are not proven pose error reductions. Eq. (31) in the 2023 paper is called ellipsoidal but gives x=1+sin(t), y=1-cos(t), hence a unit circle. Do not infer three distinct paths from the labels. Exact 2020 gain and convergence claims remain unverified. Seek licensed campus PDF or author-supplied version and inspect actual equations, table and plots. Keep the general method claim; qualify or hold specific numerical results until verified.

### 2. Wrong citation and source correction
Zhang2024 DOI 10.3390/machines12030198 resolves to a four-wheel-drive Ackerman chassis mechanical optimization study. Search of extracted full text finds no backstepping. MAP-0068 therefore has a source scope mismatch. Preserve other occurrences, notably MAP-0039 from B3B.1. Ma et al. 2024 DOI 10.13209/j.0479-8023.2024.011 is a candidate for combined BSC/SMC; its abstract reports tracking accuracy and robustness, not a specific faster convergence time. Do not globally replace the citation key or claim it is the intended original reference.

Dumitrascu et al. author-uploaded full conference text is now readable and states recursive decomposition directly. It studies trajectory tracking of a differential-drive PowerBot, not this CLMR static pose. The paper itself shows fourth author A. Filipescu Jr.; local entry has three. Proposed metadata review only. Rabbani and Memon 2021 addresses both posture stabilization and tracking with specialized transformed dynamics, nonzero initial-coordinate/domain conditions and simulated parking. Mnif's CLMR paper provides another specialized discontinuous chained-form BSC stabilization example, with x1(0)!=0. Neither proves thesis implementation. BSC is a Lyapunov design method and can address posture stabilization; a suitable BSC formulation is not inherently inferior to DLM.

### 3. Independent strict-feedback derivation, not thesis implementation
The snapshot contains eq:dotx1 and eq:dotx2 exactly:
- x1dot=f1(x1)+g1(x1)x2
- x2dot=f2(x1,x2)+g2(x1,x2)u

For a differentiable virtual control alpha(x1) and positive definite V1 such that V1_prime(f1+g1*alpha)<=-W1, define z=x2-alpha. V=V1+0.5*z² gives
Vdot<=-W1+z[V1_prime*g1+f2+g2*u-alpha_prime*(f1+g1*x2)].
Choose u=[alpha_prime*(f1+g1*x2)-f2-V1_prime*g1-k*z]/g2, g2 nonzero, k>0. Then Vdot<=-W1-k*z². Under appropriate smoothness, equilibrium, local positive definiteness and domain hypotheses, the composite closed loop is AS if W1 is positive definite. For a global result need global conditions and properness/boundedness. This derivation establishes the standard scalar template only, not whether the CLMR admits the structure or whether the implementation matches it.

### 4. Static-goal degeneracy example
He2023 eq. (4) uses v=vc cos(theta_e)+k1 Xe and omega=wc+k2 vc Ye+k3 sin(theta_e). For a fixed reference vc=wc=0 and errors Xe=theta_e=0, Ye nonzero, both commanded inputs equal zero. Thus nonzero lateral error persists; the target is not globally attractive for this simple frozen-reference use. The analytical counterexample CSV evaluates one illustrative point; no simulation. The actual thesis BSC law may differ. Do not infer that the thesis code is wrong or that all BSC laws fail point stabilization. Inspect the actual reference generation, state/error mapping, gain signs, candidate V and domain first.

For a standard rear-axle bicycle model, feasibility requires omega=v*tan(delta)/L and |omega|<=|v|tan(delta_max)/L. At standstill there is no yaw from steering alone. Steering/velocity limits, sampling, noise, finite thresholds, angle wraps and switch between goals can invalidate the nominal proof. Keep both methods' nominal model analysis separate from empirical practical performance. Common reference frame, constraints, target states, initial conditions, localization, switching rules and metric definitions matter to fairness; equal numeric gains are not a requirement. Offline GA is not evidence of online computing cost. No runtime or tuning-effort comparisons measured here.

## Codex handoff
Extract this folder to writing_evidence/W9.1B.3B.3. Read current Bab I–III and BSC Python implementation without changes. Record exact equation labels, file lines, sign conventions, reference quantities, applied velocity/steering, zero-speed conditions, goals, reverse logic, sample time, and stop conditions. Use equation_audit.csv and comparator_fairness_checklist.csv. Review numerical and metadata proposals separately. Do not run simulation, PyBullet, physical sessions, new calibration/statistical tests or compile LaTeX. Do not patch manuscript, bibliography or production code without separate authorization. Stop after this batch. The next thematic audit may address localization (ArUco, odometry, calibration, homography) and remaining literature/quantitative claims as separate batches.

## Evidence URLs
- Dumitrascu2011: https://www.researchgate.net/publication/252056969_Backstepping_control_of_wheeled_mobile_robots | Introduction, author line; §IV simulations and experiments, eq. (16) vicinity | RELEVANT_FULL_TEXT_INSPECTED
- Rabbani2021: https://www.mdpi.com/2079-9292/10/16/1992 | Introduction, Theorem 1; §5 posture stabilization (67)–(73), §6.2 Figs 7–10 | RELEVANT_FULL_TEXT_INSPECTED
- Hassani2020: https://ieeexplore.ieee.org/document/9318221 | Live browser: abstract, author/DOI, sections II–V; PDF link states no access; Figures section sign-in required | PUBLISHER_ABSTRACT_ONLY
- He2023: https://www.mdpi.com/2076-0825/12/8/326 | Abstract, §2 eq. (4), §2.2.2, §3.3 Algorithm 1 | RELEVANT_FULL_TEXT_INSPECTED
- Zhang2024: https://www.mdpi.com/2075-1702/12/3/198 | Abstract, Introduction; full-text backstepping search | RELEVANT_FULL_TEXT_INSPECTED
- Hassani2023_PROPOSED: https://pubs2.ascee.org/index.php/IJRCS/article/download/1110/pdf#page=21 | pp.942–943 eqs. (30),(31); p.949 narrative and Table 2; reference list | RELEVANT_FULL_TEXT_INSPECTED
- ARCak2018_SUPPLEMENT: https://people.eecs.berkeley.edu/~arcak/resources/EE222ME237notesSp18.pdf#page=55 | Lecture 13, virtual input and augmented V | RELEVANT_FULL_TEXT_INSPECTED
- Mnif_PROPOSED: https://journals.sagepub.com/doi/pdf/10.5772/5819#page=1 | Abstract, eqs. (1),(2),(38),(39); Conclusion | RELEVANT_FULL_TEXT_INSPECTED
- Ma2024_PROPOSED: https://xbna.pku.edu.cn/EN/10.13209/j.0479-8023.2024.011 | Abstract and keywords | PUBLISHER_ABSTRACT_ONLY
