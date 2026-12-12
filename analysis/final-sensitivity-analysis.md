# How the closure finding changes

Beyond the Patch · Sensitivity analysis · December 12, 2026

Two decisions have the greatest bearing on the result. One concerns what counts as closure. The other concerns which historical documents a reader can still inspect. Both can produce a count of zero, for different reasons.

## 1. Require administrative authorization

The original analysis credited a technical transition when an assessment after remediation supported a decision to change or end the technical response. Two records met that interpretation.

| Record | Basis for technical credit | Limit |
|---|---|---|
| PAN-OS P3400-042 | A fresh support-file assessment following remediation | The assessment does not identify a formal closing authority. |
| MOVEit M34362-007 | Cleanup checks and verification associated with reopening the service | The checks leave the decision to close the investigation unspecified. |

The [decision log](../data/pilot-decisions-2026-11-21.csv) preserves the earlier MOVEit judgment of 0/0 and the revision to 2/3. Reopening a service alone would not qualify. The recorded decision credits the checks that precede reopening. This is an interpretive choice, particularly where suspected disclosure remains unresolved.

Keeping all 37 units but requiring an explicit administrative decision reduces the count from **two cases to zero**. The absence of that instruction in a source set says nothing about the internal approval process an organization may have used.

## 2. Omit the original PAN-OS article S010

The historical observation for S010 remains available in the research record, but the original page was not captured in full. Removing all seven rows for that source leaves 252 rows. MOVEit is then the only case retaining technical disposition credit.

The PAN-OS verification score remains 3/3. S001 still describes how to check a protective measure. The specific support for checking the installed build supplied by S010 disappears. This is an instance where the maximum stays constant even though a reviewer loses a useful check.

## 3. Add the MOVEit extortion scenario separately

The primary scenario permits possible disclosure without assuming an extortion demand. Under the additional scenario, the [seven guide records](../data/moveit-sensitivity-records-2026-11-21.csv) add one document to the twelve MOVEit units. The [recalculation](../data/moveit-sensitivity-summary-2026-11-21.csv) therefore covers 13 units and 91 rows for this case alone.

| Task | Primary MOVEit | With guide | What changed |
|---|---:|---:|---|
| Containment | 2/0 | 3/0 | Page 21 gives an ordered sequence and fallback. It identifies no observation confirming isolation. |
| Disposition | 2/3 | 2/3 | Page 26, step 18, introduces a designated authority and criteria for ending the incident. The guide itself scores 2/1 for that role. |

The other five category maxima stay the same. The administrative role is the most important addition for the closure question, yet it is invisible in the maximum because the technical assessment already scored higher for evidence specificity. The guide remains outside the primary five-case count.

## 4. Retain only sources with the original version preserved

The December check applies the same capture rule to every case. The definition of technical disposition remains fixed.

![Two cases support a technical transition in the historical comparison, one after removing S010, and zero when original captures are required.](figures/sensitivity-analysis.png)

*Figure 4. Each comparison retains five cases. Removing documents changes the amount of evidence available within each case.*

| Case | Historical units | Retained originals | Rows remaining | Verification score before and after |
|---|---:|---:|---:|---|
| PAN-OS | 10 | 9 | 63 | 3/3 → 3/3 |
| MOVEit | 12 | 1 | 7 | 2/2 → 1/0 |
| Outlook | 4 | 1 | 7 | 1/0 → 0/0 |
| Print Spooler | 6 | 6 | 42 | 3/3 → 3/3 |
| Log4j | 5 | 5 | 35 | 2/3 → 2/3 |
| **Total** | **37** | **22** | **154** | |

The restriction removes 105 rows, including both positive technical disposition records. It leaves the retained KEV entry for MOVEit and the mailbox procedure for Outlook. Neither remaining document can reproduce the original breadth of coverage for its case.

Three cases still identify verification evidence, compared with four in the historical comparison. No positive technical disposition record remains. The strongest defensible conclusion is that **both technical findings depend on earlier observations whose original wording cannot be fully rechecked from the retained captures**. The restricted set cannot establish that the original publications lacked those passages.

## Calculation notes

Join the [primary records](../data/pilot-records-2026-11-21.csv) to the [register](../data/pilot-source-register-2026-11-21.csv) on both `case_id` and `source_id`. Start from the primary rows for each comparison. For the single exclusion remove only the pair P3400 and S010. For the retained subset select `exact_raw_capture = Retained` before taking separate maxima on each scale by case and category. Count distinct cases with positive technical disposition evidence. The administrative comparison instead uses the meaning of the passage, as documented in the [revision memo](pilot-revision-memo-2026-11-21.md).
