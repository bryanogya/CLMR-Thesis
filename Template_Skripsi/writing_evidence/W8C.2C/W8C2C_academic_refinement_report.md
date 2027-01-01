# W8C.2C — Academic Refinement Report

## Scope and result

Chapter III was reviewed at the level of individual prose/list source-line units, equations, quantitative parameters, methodological procedures, architecture data flows, tables, figures, and diagrams. Three limited editorial corrections were applied to `mainmatter/bab3.tex`: one spelling correction (`Kemduian` to `Kemudian`), one missing word boundary (`variabelk` to `variabel`), and one hyphenation correction (`benar benar` to `benar-benar`). No controller equation, numerical configuration, experimental result, figure structure, or table content was changed.

The paragraph register contains 236 substantive prose/list source-line units. All 236 were individually reviewed: 3 were revised and 233 required no change. This inventory deliberately records source-line units rather than merging prose across LaTeX line breaks; the basis is stated in the inventory file.

All 15 displayed equation environments were individually reviewed and preserved. The 15 methodological procedures, 31 quantitative parameters, 12 architecture/data-flow connections, and 11 table/figure/diagram objects were individually classified in their respective registers.

## Methodological consistency

The chapter distinguishes the ideal bicycle model used for controller formulation from the multibody simulation plant and distinguishes simulator state feedback from the planned physical camera–ArUco localization. The current text does not describe wheel encoders, wheel odometry, or odometry-based fusion as components of the physical architecture.

The physical implementation remains incompletely verified: camera calibration, marker-to-rear-axle offset, marker-loss handling, communication behavior, actuator calibration, and physical performance are recorded as dependencies rather than asserted results.

## Item requiring review

The software-architecture TikZ diagram labels the controller-to-driver connection as `PWM (v, delta)`. The surrounding text supports `v` and `delta` as high-level commands, but does not establish that they are themselves PWM signals. This substantive diagram correction was not applied because the task requires user approval before architecture changes. It is recorded in the architecture audit and table/figure review as `REQUIRES_USER_DECISION`.

## Citations and terminology

No citation command occurs in the current Chapter III source; therefore the Chapter III literature-dependent claim and citation-occurrence inventories contain zero records. This is a coverage result, not evidence that all claims have been externally verified. Terminology inconsistencies and mixed-language terms were recorded for later cross-chapter/editorial review; no broad terminology rewrite was performed.

## Validation boundary

No simulation, PyBullet client, hardware experiment, statistical test, or automated LaTeX compilation was run. Manual LaTeX compilation remains required after review. The next chapter-specific task must not begin until this evidence package and the architecture-label decision are reviewed.
