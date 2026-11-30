# Cross-receptor structural comparison — prospective protocol

2026-11-30 | MOLITOR Research | Draft, not peer reviewed. No new structural measurements are reported here.

## Question
Are state-associated helix displacements reproducible across independent structures within GPR55, CB1 and CB2 when construct, ligand, and alignment choices are explicitly controlled?

## Dataset and provenance
Use experimentally determined human receptor structures from RCSB PDB. Record accession, download date, SHA-256, experimental method, resolution, receptor chain, construct mutations, missing residues, ligand, signaling partner and state assignment evidence. Use UniProt canonical sequences and curated GPCRdb generic positions for cross-receptor mapping; do not assume equal residue numbers or identical segment boundaries. GPR55 state assignments must be checked against primary depositions. Sources: https://www.rcsb.org/ ; https://www.uniprot.org/ ; https://gpcrdb.org/ .

## Analysis plan
1. Within each receptor, select independently deposited active/inactive models and same-state comparators where available. Record exclusions before measuring distances.
2. Use model 1 C-alpha atoms with positive occupancy; resolve alternate conformers deterministically by occupancy then identifier. Exclude ambiguous mappings and report coverage per helix.
3. Fit matched TM3/4/5 core positions using proper-rotation Kabsch alignment; repeat with all common helical core positions and leave-one-helix-out fits as sensitivity analyses. Across receptors use validated generic positions only. If mapping coverage is inadequate, report within-receptor results without cross-receptor superposition.
4. Report per-helix RMS displacement, median displacement, matched residue count and fit residual. For ligand contacts use minimum heavy-atom distance at 3.5, 4.0 and 4.5 angstrom thresholds; distinguish count from fraction of observable residues. Do not equate distances with affinity.
5. Report same-state and cross-state comparisons separately. Treat structures, not residues, as observational units; avoid pseudoreplication and significance claims with small samples. Record shared experimental datasets and nonindependence.

## Decision criteria
A qualitative state-associated displacement pattern is supported only if its direction is robust across fit choices and exceeds observed same-state variability in independent comparisons. Otherwise report inconclusive. Construct, ligand and signaling-partner confounding precludes causal interpretation. Cross-receptor differences do not establish shared activation mechanisms.

## Required outputs
Versioned structure manifest, residue mapping table, pairwise metrics CSV, cutoff sensitivity CSV, executable code, environment lockfile, tests of rotation/reflection and missing residues, and a limitations report. Independent reproduction remains pending. No new results or clinical implications are claimed.

## Deutsch
Prospektives Vergleichsprotokoll für GPR55, CB1 und CB2. Innerhalb jedes Rezeptors werden Zustandsunterschiede mit der Variabilität gleichartiger Strukturen verglichen. Rezeptorübergreifende Zuordnungen erfordern validierte generische Positionen. Ergebnisse sind erst nach tatsächlicher Berechnung und Qualitätskontrolle zu berichten.
