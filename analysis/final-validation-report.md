# Checking the five-case results

December 12, 2026

Run the two commands in the [README](../README.md) from the repository root. Both use the published records. Neither retrieves a replacement for a missing source.

The [November validator](check-pilot-2026-11-21.mjs) passed its checks on identifiers, source joins, category grids, score ranges, original values, maxima and tied source lists for the primary and sensitivity data.

The [December calculation](check-final-results.py) reproduced the 37 source units and 259 records. Each combination of a case and document version contributes one record per task. The first two columns of counts use a positive score. The last two require scores of at least 2 on both scales in the same record.

| Task | Cases with actions | Cases with evidence | Records meeting both thresholds | Cases represented |
|---|---:|---:|---:|---:|
| Exposure | 5 | 5 | 14 | 4 |
| Investigation | 4 | 4 | 18 | 4 |
| Containment | 5 | 3 | 12 | 3 |
| Identity response | 3 | 2 | 4 | 2 |
| Recovery | 3 | 3 | 5 | 3 |
| Verification | 5 | 4 | 14 | 4 |
| Technical disposition | 2 | 2 | 2 | 2 |

Removing the seven rows for PAN-OS S010 leaves 252 rows and one case with disposition evidence. Starting again with the full set and retaining only preserved versions leaves 154 records and no such case. The [sensitivity analysis](final-sensitivity-analysis.md) distinguishes this restriction from the separate question of whether a source identifies a formal closing authority.

The calculation also checks the seven separate MOVEit records and the presence of 20 additional CVEs outside the primary sample. These checks address arithmetic and record structure. Interpretation of the sources, completeness of retrieval and the value of the proposed checklist in practice remain outside their scope.
