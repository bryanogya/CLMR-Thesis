# W9.1B.3B.4 — Localization, Camera Calibration and ArUco
Status: W9_1B3B4_COMPLETE_WITH_DOCUMENTED_LIMITATIONS
Date: 2027-01-02

## Scope
Read W9.1B.2R corrected mapping, atomic claims and retrieval manifest. Reviewed 31 historical mappings (20 cited sources), MAP-0014–0016, 0021, 0026, 0031 and 0069–0093, with no overlap with previous B3B.1–3 alignment IDs. Two supplemental official docs. The source reports were inspected for relevant sections, not line-by-line complete article review. No metadata-only claim is marked scientifically verified. Historical mappings remain intact; corrected citation targets are separate. Docking-specific mappings and evaluation metrics outside this range are deferred.

## Access and alignment
Cited source access: {'FULL_TEXT_SECTIONS_INSPECTED': 12, 'OFFICIAL_DOCUMENTATION_INSPECTED': 6, 'ABSTRACT_OR_LANDING_ONLY': 2}.
Mappings: {'SUPPORTED_WITH_QUALIFICATION': 15, 'QUANTITATIVE_MISATTRIBUTION': 2, 'SUPPORTED': 6, 'PARTIAL_SUPPORT': 2, 'SOURCE_SCOPE_MISMATCH': 1, 'UNVERIFIED_FIGURE_PROVENANCE': 3, 'UNVERIFIED_INSUFFICIENT_ACCESS': 1, 'UNSUPPORTED_COMPARATIVE_GENERALIZATION': 1}.
Current official docs establish content and identity candidates, not exact historical edition. Publisher article access and authorized institutional/author copies prioritized. Shipitko exact figures and Bakti full text unresolved. Source URLs, versions, locators, status and limits in source_inspection.csv.

## Key findings
1. He2017 Table 1: standard combined BDS+GPS signed component means 99.2, -35.5, -395.0 m (east, north, up). Enhanced receiver GPS alone: 6.2, 4.7, 16.3 m. Do not interpret signed component means as mean Euclidean distance or universal GPS performance.
2. Wiech2019 reports x/y uncertainties 2/3 mm and heading uncertainty 0.02 rad (~1.146°) in their setup. Their discussion of <5 cm at distances below 4 m is not a universal mean error. Do not use as calibration evidence for this thesis.
3. Joon2023 is an onboard leader-follower EKF camera study, not an overhead camera precedent. Wiech is a closer methodological source. No literature-wide novelty claim established.
4. Pinhole projection is linear in homogeneous projective form, with scale division; Brown-Conrady standard coefficients use dimensionless normalized coordinates, not raw pixel values. Tangential distortion is different from perspective warp; verify forward sign convention given Chaudhry's caption/prose inconsistency.
5. MRE and RMSE use global pointwise residuals, distinct from the OpenCV tutorial legacy aggregation. Earlier W8C.2E.2 numbers are conversation-reported, not recalculated. Pixel fit does not prove physical world accuracy.
6. Homography maps a plane. If reference markers are at a different height from robot marker, parallax can cause significant bias even with a good calibration fit. A hypothetical ideal overhead camera at 2 m, marker 0.13 m above reference plane and a 1 m offset gives 0.0695 m radial bias; not a measured thesis value. Check image-space undistortion and homography direction, independent validation, yaw reference and marker-to-rear-axle rigid transform. PnP and planar H must not be conflated.
7. Snapshot AC-0011–0013 explicitly excludes physical wheel encoder and odometry. Do not resurrect earlier odometry assumptions. Verify current implementation separately, including marker-loss/stale pose behavior. No inference that code or hardware actually matches the snapshot.
8. Figure provenance and historical doc editions remain open. Bibliography proposals include Chaudhry published DOI, epon DOI suffix repair, Kim duplicate authors and Garrido-Jurado DOI. Nothing edited.

## Handoff to Codex
Copy this folder under writing_evidence/W9.1B.3B.4. Check exact current TeX citations against reviewed_citation_target rather than relying on defective historical sentence boundaries. Inspect current code, calibration/H files and figure assets read-only when available; confirm frame definitions, marker height, projection consistency, pose lever arm, stale data and existing independent validation. Do not run recalibration, simulations, physical tests, new statistics, LaTeX compile, or change production files as part of this phase. No next phase started. Review high findings before authorizing corrections. Keep document revisions and original evidence unchanged.

## Limits
Only uploaded evidence snapshot and earlier handoffs available, not actual Git checkout/manuscript/bibliography/code/assets. No git diff check possible. No physical measurement, recalculation or image authentication. No claim about actual production H, camera height, marker offset or software version. PDF access via web extraction; no exact visual comparison of local figures. No direct write to user's E: drive. All source claims scoped to inspected text.
