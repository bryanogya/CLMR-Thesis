# W9.1B.3B.2 — Point stabilization and Lyapunov audit

Status: `W9_1B3B2_COMPLETE_WITH_DOCUMENTED_LIMITATIONS`  
Date: 2027-01-02 (Asia/Jakarta)

## Scope and decision
Reviewed MAP-0048–MAP-0063, 16 mappings, 15 original claim IDs, 15 cited sources, 2 supplementary sources. This batch covers Bab II lines 166–407 in the citation snapshot. Earlier introduction/literature review performance claims and backstepping-specific derivation remain separate. Original W9.1B.2R, B3A, B3B.1 files are read-only inputs. No manuscript, bibliography or code available in this workspace. No tests of robot, simulation or thesis compilation were run. No repository diff check possible.

## Evidence results
- PARTIAL_SUPPORT: 3
- SOURCE_SCOPE_MISMATCH: 2
- SUPPORTED_WITH_QUALIFICATION: 3
- ABSTRACT_ONLY_UNVERIFIED_DETAIL: 3
- FIGURE_CANDIDATE_MATCH: 2
- NEEDS_QUALIFICATION: 3

11 cited sources have relevant full-text content inspected, 4 have only abstract/excerpt evidence in this pass (Wu, Hosseinnajad, Widyotriatmo, Andreev). Two supplementary sources were examined. Full-text access does not imply exact claim alignment. Existing citation IDs were preserved even where actual citation target differs. The paragraph at line 166 indicates Petrov cites loss of linearized controllability, Alwan cites the consequence/definition, and De Luca cites Brockett; it does not directly cite the following PID assertion.

## Foundational source and conditional derivation
Aicardi, Casalino, Bicchi, Balestrino (1995), equations (4), (6), (9), (11), (12), is a direct foundational source for the unicycle polar Lyapunov steering law. [University-hosted paper](https://www.centropiaggio.unipi.it/sites/default/files/vehicles-RA-MGZ95.pdf#page=1). This source is not in the parsed bibliography. Han and Wang's [arXiv manuscript](https://arxiv.org/pdf/2408.10941) provides an analogous controller under different polar conventions; Remark 1 expressly distinguishes polar GAS from Cartesian attractivity.

The snapshot does not contain the actual thesis DLM equations or code definitions; the following is an independent conditional check of the law described in conversation, not a confirmed implementation audit.

Define d=(xg-x,yg-y), rho=||d||, psi=atan2(dy,dx), alpha=psi-theta. For a fixed target and rho>0:
- rho_dot = -v cos(alpha), psi_dot = v sin(alpha)/rho, alpha_dot = psi_dot-omega.
- Let beta=psi-theta_g; beta_dot=psi_dot. Let f(alpha)=sin(alpha)cos(alpha)/alpha and f(0)=1.
- With v=kr rho cos(alpha), omega=ka alpha+kr f(alpha)(alpha-kb beta), kr,ka>0, kb<0, use V=(rho²+alpha²-kb beta²)/2.
- Substitution gives rho_dot=-kr rho cos²(alpha), alpha_dot=-ka alpha+kr kb beta f(alpha), beta_dot=kr sin(alpha)cos(alpha). Cross terms cancel and Vdot=-kr rho² cos²(alpha)-ka alpha²≤0.
- In extended polar space Vdot=0 forces rho=alpha=0; alpha_dot=kr kb beta there. Only beta=0 stays in the zero-derivative set. LaSalle applies with a well-posed extended autonomous system and a compact positively invariant sublevel (or proper global function with hypotheses globally met). This is not directly a proof at the physical origin because the polar map is undefined there.
- If instead beta=theta_g-psi, beta_dot=-psi_dot. Keeping the same control expression with kb<0 produces an extra sign-indefinite term 2 kr kb beta sin(alpha)cos(alpha). For that convention the consistent expression is omega=ka alpha+kr f(alpha)(alpha+kb beta). The illustrative static evaluation in conditional_sign_check.csv gives positive derivative for the inconsistent convention. Confirm actual sign definitions, gain sign, wrap behavior and candidate V before any change.

The angle convention, forward/reverse admission, boundary wrapping, rho=0 behavior and small-alpha handling are not verifiable from these CSVs. Do not interpret the conditional check as evidence the production law is wrong.

## Bounded CLMR
For bicycle model, omega=v tan(delta)/L. A virtual independent pair (v,omega) is feasible only when |omega|≤|v|tan(delta_max)/L, with omega=0 if v=0 for finite steering. Example: alpha=pi/2 leads to v=0 but nominal omega=ka*pi/2, which is not feasible for a standard bounded-steering CLMR. A steering clamp generally changes the actual error dynamics and the nominal cancellation. A single continuous fixed-goal proof does not cover sampling, actuator limits, localization noise, switching targets, stopping tolerances or hybrid logic. Present nominal derivation, implementation adaptations and experimental performance separately. See B3B.1 for distinction between virtual and physical inner wheel steering limit.

## General stability corrections
- V positive definite and Vdot nonpositive give stability under standard autonomous assumptions, but not necessarily attractivity. A constant state with Vdot=0 is a simple counterexample. Strict negativity away from equilibrium is sufficient for local AS with standard assumptions. LaSalle needs the largest invariant subset and compact positive invariance, not only E={Vdot=0}.
- Class-K bounds do not imply global bounded V or an explicit convergence rate. A global result needs global conditions and properness/boundedness of trajectories as relevant.
- Brockett concerns smooth time-invariant pure-state feedback for the relevant regular driftless model, not every nonholonomic system or all PID uses.
- Exact pose under persistent disturbances cannot be guaranteed by citation to a path-tracking paper alone.
- Hilhorst Figure 2.1 and Azizi Figure 2(b) are plausible source figures. Azizi credits Medio and Lines [44]. Neither actual local image was supplied. Verify before asserting exact attribution or permission.
- Metadata proposals are separate and unexecuted. No bibliographic edits.

## Codex handoff
Place this folder under writing_evidence/W9.1B.3B.2. Review actual bab2.tex, bab3.tex, DLM controller implementation and supplied figures read-only first. Compare error definitions and signs against EQ-03–EQ-09. Confirm applied v and omega and whether steering limit is a virtual angle or physical wheel angle. Report exact file/line/label evidence. Do not silently substitute the conditional derivation for the manuscript. Do not execute simulations, statistics, physical camera, compile or alter protected files. This batch ends here; the next themed audit may address backstepping and related literature separately, after authorization.

## Source locators
- Petrov2025: https://www.mdpi.com/2227-7390/13/1/1 | Introduction; §3.2; Conclusion | RELEVANT_FULL_TEXT_INSPECTED
- Alwan2024: https://ijtech.eng.ui.ac.id/download/article/6908 | Introduction, model scope; text search controllability | RELEVANT_FULL_TEXT_INSPECTED
- DeLuca1998: https://www.gdr-robotique.org/cours_de_robotique/online/Rob-Motion_Laumond/Ch4-Rob-Motion_DeLuca-Oriolo-Samson.pdf#page=15 | Controllability at a point; around PDF p.15, lines 324–359 | RELEVANT_FULL_TEXT_INSPECTED
- Li2023: https://www.sciengine.com/cfs/files/pdfs/view/2329-9266/9FC709346D7747DCAE15CACF95A0D6F1.pdf#page=1 | Introduction and CLF/CBF discussion, eq. (23) | RELEVANT_FULL_TEXT_INSPECTED
- Wu2025: https://www.sciencedirect.com/science/article/abs/pii/S0921889025001265 | Highlights, abstract, visible introduction lines 42–73 | ABSTRACT_OR_EXCERPT_ONLY
- Hilhorst2015: https://lirias.kuleuven.be/retrieve/d37aee65-45f6-4b33-b0fd-4d6b14c49534#page=1 | §2, printed pp.10–11, Figure 2.1, Theorem 1 | RELEVANT_FULL_TEXT_INSPECTED
- Sontag1998: https://www.sontaglab.org/FTPDIR/sontag_mathematical_control_theory_springer98.pdf#page=4 | §5.7, pp.225–229, Lemmas 5.7.4 and 5.7.8 | RELEVANT_FULL_TEXT_INSPECTED
- Moorthy2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC9395828/pdf/#page=1 | Abstract, §4.7 Stability Analysis; eq. (33) | RELEVANT_FULL_TEXT_INSPECTED
- Shahab2025: https://www.mdpi.com/2218-6581/14/5/59 | §6–7, eqs. (26)–(35) | RELEVANT_FULL_TEXT_INSPECTED
- Khalil2002: https://lewisgroup.uta.edu/Lectures/hassan%20Khalil%20Nonlinear%20Systems%20%283rd%20Edition%29.pdf#page=144 | §4.2, printed p.128, Theorem 4.4 and Corollary 4.1 | RELEVANT_FULL_TEXT_INSPECTED
- Azizi2021: https://radar.brookes.ac.uk/radar/file/b1cbde9c-0951-4fa0-8072-e81d896846d7/1/6626842.pdf#page=5 | §3.2.1, Figure 2(b), ref. [44] | RELEVANT_FULL_TEXT_INSPECTED
- Han2024: https://arxiv.org/pdf/2408.10941 | §III, (20)–(22), Prop.1, Remark 1 | RELEVANT_FULL_TEXT_INSPECTED
- Hosseinnajad2024: https://link.springer.com/article/10.1007/s10846-024-02152-w | Abstract and article metadata: model, ESO, BLF backstepping | ABSTRACT_OR_EXCERPT_ONLY
- Widyotriatmo2024: https://onlinelibrary.wiley.com/doi/abs/10.1002/rob.22283 | Abstract, lines 158–160 | ABSTRACT_OR_EXCERPT_ONLY
- Andreev2023: https://ieeexplore.ieee.org/abstract/document/10349567 | Abstract search result | ABSTRACT_OR_EXCERPT_ONLY
- Aicardi1995_PROPOSED: https://www.centropiaggio.unipi.it/sites/default/files/vehicles-RA-MGZ95.pdf#page=1 | Printed pp.28–30; eqs. (3),(4),(6),(9),(11),(12) | RELEVANT_FULL_TEXT_INSPECTED
- Liberzon_NOTES_SUPPLEMENT: https://liberzon.csl.illinois.edu/teaching/ece528notes.pdf#page=23 | §9.1, Theorem 9.1 | RELEVANT_FULL_TEXT_INSPECTED
