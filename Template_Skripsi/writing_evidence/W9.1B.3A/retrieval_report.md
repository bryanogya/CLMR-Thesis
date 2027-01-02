# W9.1B.3A: Literature retrieval and identity recovery

Status: **W9_1B3A_COMPLETE_WITH_DOCUMENTED_LIMITATIONS**

Date: 2027-01-02

## Scope and method

Input: W9.1B.2R.zip, SHA-256 ffd772d6a6019010fc6edeeea5e59a4cc58dc44d0f1106e8fa44d1127acb9a19.

Read all 67 manifest rows, 28 priority rows, 16 affected historical rows, 90 claim records, 99 claim-source mappings, 92 citation commands, and 136 corrected bibliography records. The deduplicated target union comprises 40 keys (33 cited and seven not cited in Bab I–III). It comprises the 28 priority keys, 16 affected records, all six previous ambiguous identities, and all three previously flagged open sources. Overlap means these counts are not additive. Of the complete 67 cited keys, 34 were outside the B3A target union and are explicitly marked not reassessed.

Public web search and document-opening requests were used to locate primary publisher, repository, author-hosted, and official documentation sources. Alternate legitimate routes were attempted for failed searches. A retrievable document means the web tool returned indexed PDF or document text, not that a local PDF was downloaded or every page was read. The document line count is an extraction diagnostic, not a page count. No paywall or access control was bypassed. Source evidence is recorded via actual URL and retrieval observation. Secondary records are clearly distinguished. The selected web retrieval log records search/open calls, but is not an exhaustive network transcript. It includes indexed result URLs that may be unrelated or unavailable; only the selected registry links and observations establish the reported outcome.

No claim-level support or contradiction is adjudicated. No full-text reading coverage is claimed.

## Priority 28 retrieval

| Actual retrieval outcome | Count |
|---|---:|
| Scholarly full-document routes exposing text | 18 |
| Public official web documents exposing text | 5 |
| Full-text candidate located but inaccessible | 1 |
| Abstract or indexed abstract only | 3 |
| Blocked or no full text retrieved | 1 |
| Total | 28 |

23/28 (82.14%) have available document text routes. Among the 18 scholarly items, some are preprints or author/institution-hosted copies rather than direct publisher copies.

### Foundations worth inspecting first in B3B

- DeLuca1998: [institution-hosted chapter](https://www.di.ens.fr/jean-paul.laumond/promotion/chap4.pdf#page=1), [INRIA bibliographic record](https://www-sop.inria.fr/arobas/publications/publi/dos98-eng.html). The latter specifies three authors and Laumond as editor. Relevant to CLMR nonholonomy and stabilization.
- Han2024: [author-hosted 2024 IEEE journal version](https://bwang-ccny.github.io/files/Papers/LCSS-2024.pdf#page=1), [arXiv v2](https://arxiv.org/pdf/2408.10941). Journal DOI 10.1109/LCSYS.2024.3492999. Inspect coordinate-domain assumptions and the distinction between polar and Cartesian stability; do not transfer conclusions to saturated Ackermann steering automatically.
- Rabbani2021: [Electronics article](https://www.mdpi.com/2079-9292/10/16/1992). Primary route for recursive integral backstepping. Compare model and objective with the specific thesis controller.
- Petrov2025: [Mathematics article](https://www.mdpi.com/2227-7390/13/1/1). Publication in 2025 issue, online December 2024. Inspect stability domain and tracking assumptions.
- Freire2022: [arXiv preprint](https://arxiv.org/pdf/2204.08980#page=1). Distinguish published IEEE version from preprint when recording equations.
- Li2023: [published-format survey PDF on SciEngine](https://www.sciengine.com/cfs/files/pdfs/view/2329-9266/9FC709346D7747DCAE15CACF95A0D6F1.pdf#page=1). Inspect CLF definitions without presuming they are identical to the thesis DLM.
- He2023: [published Actuators article](https://www.mdpi.com/2076-0825/12/8/326). Examine the distinction between trajectory tracking and point stabilization.
- Ma2019: [Sensors article](https://www.mdpi.com/1424-8220/19/21/4816); [PMC PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC6864737/pdf/#page=1). Ackermann localization methodology.
- epon2024: [open Springer article](https://link.springer.com/article/10.1007/s40799-023-00646-0). ArUco pose estimation in structural dynamics. Its application domain differs from the robot.
- Chaudhry2025: [Tampere University published journal PDF](https://cris.tuni.fi/ws/portalfiles/portal/153058037/Deep-BrownConrady_Prediction_of_Camera_Calibration_and_Distortion_Parameters_Using_Deep_Learning_and_Synthetic_Data.pdf#page=1). DOI 10.1109/TASE.2025.3588584, CC BY 4.0.
- OpenCV2024a/b and Mathworks2012/2012b: current official docs accessible, but dates/versions must be recorded correctly. For MRE/RMSE compare actual definitions and implementation; preserve W8C.2E.2 unless separately approved evidence supports a revision.

### Five unresolved priority full-text access routes

| Key | Outcome | Recommended legal retrieval |
|---|---|---|
| Hassani2020 | IEEE challenge; secondary bibliographic corroboration; no original content | Campus IEEE access or author request; verify integrity status on official record before reliance |
| Dumitrascu2011 | University record and ResearchGate full-text listing; original paper not opened | IEEE Xplore document 6085715 or author request; check fourth author |
| Wu2025 | Publisher abstract only; full page failed | Institutional ScienceDirect or author |
| Widyotriatmo2024 | Wiley full page redirects to abstract | Institutional Wiley or ITB author/repository |
| Andreev2023 | Indexed IEEE abstract; direct page only shell | Institutional IEEE or author |

A secondary aggregation result for Hassani2020 displayed a possible withdrawal label. No official retraction notice was retrieved. Treat it strictly as an unresolved integrity check, not a confirmed retraction.

## Identity recovery

All six previously ambiguous source identities have been located, but four current web-document identities lack verification of the historical revision/year:

| Key | Identity evidence |
|---|---|
| DeLuca1998 | Three authors, 1998 Springer chapter, Laumond editor |
| Gu2017 | Tianyu Gu, Carnegie Mellon University doctoral dissertation, May 2017 |
| OpenCV2024a | official OpenCV tutorial, current redirected release 4.13.0 |
| Mathworks2012 | official What Is Camera Calibration? page, R2026b |
| Mathworks2012b | official Evaluating the Accuracy of Single Camera Calibration page, R2026b |
| calibio2026 | official Calib.io generator, date not verified |

The third open source from W9.1B.2R (Wiech2019), plus Han2024 and Chaudhry2025, now have actual retrievable document-text routes. This resolves the prior incomplete retrieval without establishing scientific claim support.

## Historical record reassessment

All 16 records were reviewed using corrected values from the balanced-brace inventory. Nine occur in the Bab I–III cited set and seven are not cited there. The latter are Mihai2012, FortiumGarra2022, Meng2022, Bluemich2009, SSM2019, NOAAmagnetic, Nobody06.

- Primary identity or publication evidence now corroborates corrected impacted fields for He2017, Ma2019, FortiumGarra2022, Gu2017, Patruno2024, He2023, DeLuca1998, Alwan2024, Azizi2021, Bluemich2009 and SSM2019, subject to individual discrepancies listed in the registry. He2017 has a repository-cover vs manuscript author-name variant, requiring follow-up if author fields are edited.
- Calib.io identity is established, but the year 2026 is not independently established.
- Meng2022 year and DOI are corroborated by secondary bibliography; primary access failed.
- Mihai2012 original page is unavailable via the search/open route; a later repost is insufficient to establish original publication date/author.
- NOAAmagnetic lacks title, author and URL. The current NOAA calculator is only a candidate, not a resolved source.
- Nobody06 appears to be a template entry, but no external identity is established.

No unused entry was removed. No parser error was treated as proof of an incorrect original bibliography field. The DOI of Azizi2021 is clean in the corrected local inventory. For DeLuca1998, the duplicated title and misassigned editor are actual bibliographic discrepancies.

## Additional metadata issues

- epon2024: article DOI 10.1007/s40799-023-00646-0. The local DOI carries /FIGURES/17, an article subresource suffix. Online 2023, issue 2024.
- Han2024: published title includes Mobile. Published journal DOI 10.1109/LCSYS.2024.3492999. Do not conflate with the later conference variant.
- Chaudhry2025: accessible peer-reviewed published-version PDF with DOI 10.1109/TASE.2025.3588584. The local arXiv URL is a different version route.
- Niu2024: proceedings identity and preprint retrieved; candidate DOI recorded with secondary provenance, must verify against the publisher before editing.
- Dumitrascu2011: author bibliography discrepancy (A. Filipescu Jr. in university record). Original conference document not inspected; confirm final author list.
- OpenCV / MathWorks: current version differs from the historical date in citation key. Do not assign a false publication year.

## Remaining mapping quality limitation

W9.1B.2R's corrected inventory retains a citation scope anomaly: MAP-0001 / CMD-0001 / AC-0001 maps Lin2023 to the CLMR selection sentence following the actual citation. The paragraph shows the citation at the end of the preceding logistics/manufacturing sentence. Before B3B, resolve this scope at the sentence level against the actual LaTeX. This is not a statement that Lin2023 supports or contradicts either claim. No historical record is edited here.

## Integrity and completion

Only new evidence artifacts were produced. The input ZIP SHA-256 matches its before-read hash. The original local Git repository and protected project files are not mounted in this task, so no working-tree diff check is claimed. No simulations, camera operations, calibration, statistics, LaTeX compilation, production code or manuscript changes occurred. Git operations: none. No papers are redistributed in this ZIP. No scientific alignment claims are asserted.

CSV structures and unique source coverage have been validated. The source registry, historical reassessment, ambiguity resolution, prior-open recheck, manual access queue, all-67 scope ledger, claim-source handoff, proposed metadata actions, findings, selected web retrieval log and JSON validation are included.

Stop here. Do not begin B3B without approval.
