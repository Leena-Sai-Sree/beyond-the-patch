# Data dictionary for the five-case study

December 12, 2026 · Beyond the Patch

Start with one example from the [primary CSV](pilot-records-2026-11-21.csv). Record `L44228-N14-L04-06` concerns how to verify a Log4j mitigation. Its score of 2/3 means that the guidance names a specific technique and connects the result to a decision. In the same document, record `L44228-N14-L04-05` concerns recovery. Its 0/0 reflects a referral that gives no recovery procedure. Both rows describe the same source, read with different questions in mind.

The file contains 259 rows covering five cases. Each of the 37 case and document-version combinations contributes seven rows. Use the five cases as the denominator when reporting how many cases contain a particular kind of guidance.

## Following a record back to its source

1. Find `L44228-N14-L04-06` in the primary CSV. Its case is `L44228`, its source is `L04` and its category is `E6`.
2. Match the case and source together in the [source register](pilot-source-register-2026-11-21.csv). The register gives the observation date and the location of the evidence.
3. Read the rationale with the cited passage in mind. Here the source recommends checking mitigation using more than one method. The conclusion is limited to the mitigation.
4. Look up `L44228` and `E6` in the [category summary](pilot-category-summary-2026-11-21.csv). The two source columns show which documents supplied the highest value for each scale.

## Fields in the primary file

Read identifiers as text. Preserve blank fields when importing. Scores use integer values from 0 through 3 under the [coding rubric](../methodology/final-research-methodology.md).

| Field | Interpretation |
|---|---|
| `record_id` | Unique row identifier within the primary file. Use it to trace an individual decision. |
| `cve` | Public vulnerability identifier. |
| `case_id` | Short case label. P3400 is PAN-OS, M34362 is MOVEit, O23397 is Outlook, P34527 is Print Spooler and L44228 is Log4j. |
| `scenario` | Deployment and compromise assumptions. Keep M34362-C-EXT separate from M34362-C. |
| `source_id` | Document identifier within a case. Join on both case_id and source_id. |
| `category` | E1 exposure, E2 investigation, E3 containment, E4 identity response, E5 recovery, E6 remediation verification or E7 disposition. |
| `applicability` | A1 indicates an applicable category in these primary scenarios. Applicability is independent of whether the source addresses it. |
| `actionability` | Ordinal score for the clarity and reproducibility of the action. |
| `evidence_specificity` | Ordinal score for the evidence identified and its connection to a decision. |
| `facet` | Narrow function supported by the passage. A broad category label alone does not imply that every function is addressed. |
| `section` | Passage locator where recorded. For a blank locator, check the rationale and original record. |
| `rationale` | Interpretation of the passage at coding time. Read alongside any later decision. |
| `series` | Historical observation or coding series. It may contain descriptive text. Use the register for observation dates. |
| `original_actionability` | Action score before recorded revisions. |
| `original_evidence_specificity` | Evidence score before recorded revisions. |
| `decision_ids` | References to the decision log. A blank indicates no decision linked in this field. |
| `record_origin` | Distinguishes historical coding from additional coding of retained text. |
| `input_file` | Historical input location. Some paths refer to private working copies. |
| `review_status` | Status when the row was prepared. Later decisions can supersede that wording. |

## Supporting tables

| File | Key and use |
|---|---|
| [Source register](pilot-source-register-2026-11-21.csv) | 37 rows keyed by case_id and source_id. Confirm cve agrees after joining. The url identifies the route, source_observed_date records the observation and scope_note limits use. |
| [Decision log](pilot-decisions-2026-11-21.csv) | Match decision_ids to decision_id and verify record_id. The date, reviewer and reason document the decision. Compare old_a and old_e with new_a and new_e. An interpretive decision can leave both scores unchanged. |
| [Category summary](pilot-category-summary-2026-11-21.csv) | 35 rows keyed by case_id and category. document_units counts the included case documents. actionability_max and evidence_max are separate maxima. actionability_sources and evidence_sources contain all tied identifiers separated by semicolons. |
| [Additional MOVEit records](moveit-sensitivity-records-2026-11-21.csv) | Seven categories for one additional guide under an extortion assumption. Exclude these rows from the primary file. |
| [MOVEit sensitivity summary](moveit-sensitivity-summary-2026-11-21.csv) | Seven recalculated categories for 13 document units under the expanded scenario. The primary MOVEit comparison uses 12. |

In the source register, `exact_raw_capture` distinguishes `Retained` from `Unavailable for original scored version`. The `sha256` digest identifies captured bytes where available. A blank `sha256` supplies no byte-level verification. The `evidence_locator` may point to an earlier record or a private archive. See [source decisions](../research-notes/final-source-disposition.md) for the effect on interpretation.

## Reading older decisions alongside the scores

Read each score pair as actionability followed by evidence specificity. Outlook E6 illustrates a general update instruction without an identified local verification artifact. When the maximum is zero, the list of tied sources is a calculation record. An inaccessible source outside the grid contributes neither a zero nor a row.

For MOVEit M34362-007, decision R09-M34362-007 explains the change from 0/0 to 2/3 for technical disposition. The original rationale still records the lack of explicit case-closure criteria. For Log4j L44228-N14-L04-05, the [December review](../analysis/pilot-coding-review-december.md) confirms acceptance of R21-01 on December 4. The derived score already reads 0/0. Do not apply the change twice.

## Separate extension records

Join the 20 [passage observations](expansion-source-observations-2026-12-05.csv) to the [source routes](../research-notes/expansion-source-routes-2026-12-05.csv) on cve. The observation table identifies vendor, product, KEV addition date, weakness identifier where available, official source, URL, section, passage interpretation and review status. The routes identify the initial vendor link, reviewed source, KEV action and next check. The blank CWE for CVE-2023-41990 reflects the retained KEV entry. The [selection rule](../methodology/expansion-selection-2026-12-05.md) explains shared bulletins and observation dates. No scores are assigned to these observations.

## Checking the totals

1. Confirm one register match per primary row and seven distinct categories per case and source.
2. Group by case and category. Take each maximum separately and retain every tied source. Compare with the 35 summary rows.
3. For the retained-original comparison, filter the joined table to `Retained` before grouping. Expect 22 units, 154 rows and all five cases.
4. Run `node analysis/check-pilot-2026-11-21.mjs` from the repository root to check the primary and MOVEit calculations. The retained-original restriction in step 3 is a separate calculation.
