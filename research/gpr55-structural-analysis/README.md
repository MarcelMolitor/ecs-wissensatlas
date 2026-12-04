# MOLITOR Research — GPR55 structural analysis

Status: exploratory computational research, not peer reviewed. 30 November 2026.

## Structures
[RCSB 9TC7](https://www.rcsb.org/structure/9TC7) (inactive, BI-6229); [9TC9](https://www.rcsb.org/structure/9TC9) (active, N171Q, BI-6229); [9GE2](https://www.rcsb.org/structure/9GE2) (ML184); [9GE3](https://www.rcsb.org/structure/9GE3) and [8ZX4](https://www.rcsb.org/structure/8ZX4) (LPI).

## Preliminary results
Shortest heavy-atom distances were calculated for 1,419 receptor residue/ligand observations across five deposited structural models. At a 4 Å cutoff the counts are 13, 17, 16, 20 and 21 respectively in the order above. Distance is not evidence of binding energy or functional causality.

C-alpha RMS displacement after fitting 65 shared identical receptor positions within selected TM3/4/5 segments (Å):

| Segment | 9TC9 | 9GE2 | 9GE3 | 8ZX4 |
|---|---:|---:|---:|---:|
| TM1 | 1.960 | 1.886 | 2.537 | 2.437 |
| TM2 | 2.428 | 2.120 | 2.239 | 1.904 |
| TM3 | 0.666 | 0.993 | 0.645 | 0.745 |
| TM4 | 0.583 | 0.779 | 0.628 | 0.609 |
| TM5 | 0.430 | 0.676 | 0.749 | 0.738 |
| TM6 | 1.266 | 1.486 | 1.790 | 1.770 |
| TM7 | 1.439 | 1.791 | 1.570 | 1.742 |

Reference: 9TC7. TM1 and TM2 show the largest segment RMS displacements in these comparisons. However, the two LPI models themselves differ by 1.123 Å (TM1) and 0.801 Å (TM2), exceeding some cross-ligand differences. The data do not establish ligand-specific conformations.

## Methods and limitations
The comparison uses model 1 C-alpha coordinates, positive occupancy, common identical residue positions mapped to human GPR55 (UniProt Q9Y2T6), and a proper-rotation least-squares fit. Selected inclusive segments: 18–46, 53–76, 92–125, 134–152, 178–190, 221–254, 259–277. Segment boundaries are provisional, not independently curated GPCRdb annotations. Fit segments are expected to show smaller displacements. Constructs, mutations, experimental conditions and activation states differ; the effects cannot be separated causally. These are deposited structural models, not new wet-lab experiments. Full source and data upload and independent reproduction remain pending.

## Deutsch
Vorläufige explorative Strukturanalyse von fünf experimentell bestimmten GPR55-Modellen. TM1 und TM2 zeigen gegenüber 9TC7 erhöhte räumliche Abweichungen. Die beiden LPI-Modelle unterscheiden sich jedoch ebenfalls, sodass eine eindeutige ligandenspezifische Konformation nicht belegt ist. Die Untersuchung ist nicht begutachtet; eine unabhängige Reproduktion steht aus.

## Next steps
Publish analysis scripts and full CSV outputs, verify mapping and segment definitions independently, compare CB1 and CB2 with the same method, and prepare a versioned archive only after review.
