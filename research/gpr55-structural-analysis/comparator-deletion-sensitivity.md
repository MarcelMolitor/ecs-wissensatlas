# GPR55 comparator-deletion sensitivity analysis

Retrospective analysis of gpr55_pairwise.csv (70 rows, five models, ten pairs). Keep 9TC7 fixed; remove each of the four other models and all pairs involving that model. For each helix calculate minimum RMSD among remaining 9TC7 pairs minus maximum RMSD among remaining non-9TC7 pairs. Three pairs per group remain in each fold. Units: angstrom. This is a deletion sensitivity check, not independent validation or cross-validation of a classifier. The fixed reference and original fit/mapping are unchanged; no new coordinates were processed.

| Excluded model | TM1 | TM2 | TM3 | TM4 | TM5 | TM6 | TM7 | Largest gap |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 9TC9 | 0.603 | 1.103 | 0.086 | -0.144 | -0.089 | 0.548 | 0.540 | TM2 |
| 9GE2 | 0.690 | 0.817 | 0.143 | 0.072 | -0.293 | 0.281 | 0.664 | TM2 |
| 9GE3 | 0.616 | 0.817 | -0.082 | -0.266 | -0.433 | 0.281 | 0.451 | TM2 |
| 8ZX4 | 0.603 | 1.382 | -0.103 | -0.266 | -0.433 | 0.297 | 0.408 | TM2 |

TM2 positive in all four folds; its relative rank is reported above. The folds are dependent and cannot address sensitivity to the sole reference structure. Obtain independently verified additional inactive models and repeat with alternate fits. Deutsch: Sensitivitätsprüfung durch Weglassen einzelner Vergleichsmodelle; keine unabhängige Validierung und keine neue Koordinatenberechnung.
