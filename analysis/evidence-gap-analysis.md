# Where the evidence runs out

Beyond the Patch · Evidence gaps · December 12, 2026

A responder reading the MOVEit advisory can identify which access to restrict. A colleague taking over the case has a different question. What did the first responder observe that showed the restriction had taken effect? The reviewed passage gives a specific instruction and leaves the second question open. A similar gap appears in Outlook.

![Action and evidence counts across seven tasks. The largest difference is in containment, with five cases describing an action and three identifying evidence.](figures/actionability-vs-specificity.png)

*Figure 2. Each bar counts the cases with a score above zero on the indicated scale. A general reference qualifies. The counts do not measure the success of a response.*

## How often does a specific instruction identify evidence in the same document?

The case maxima summarize the strongest guidance available across a collection. They can obscure how often a reader has to move between documents. As an additional descriptive check, the last two columns count records in which **both scores reach at least 2 in the same document and category**. At that threshold the source describes a specific action and names an observation, artifact or result. The threshold does not establish that the evidence is sufficient to close an incident.

| Task | Cases with an action | Cases with evidence | Records meeting both thresholds | Cases represented by those records |
|---|---:|---:|---:|---:|
| Exposure | 5 | 5 | 14 | 4 |
| Investigation | 4 | 4 | 18 | 4 |
| Containment | 5 | 3 | 12 | 3 |
| Identity response | 3 | 2 | 4 | 2 |
| Recovery | 3 | 3 | 5 | 3 |
| Remediation verification | 5 | 4 | 14 | 4 |
| Technical disposition | 2 | 2 | 2 | 2 |

There are five cases and 37 document records per task. A document can address several tasks, and a case with more sources has more opportunities to contribute records. The counts should therefore be read within each row. They are unsuitable for ranking publishers.

Investigation and verification each have qualifying evidence in four cases. The underlying records differ. Outlook contributes investigation evidence but no local update check. Print Spooler contributes verification evidence but no investigation procedure under the assumed compromise. The same count conceals two very different needs.

## Containment and identity response

MOVEit and Outlook account for the entire difference between the containment bars. Both source sets describe access restrictions. Neither specifies a confirmation artifact for containment in the passages scored. A practical response record could capture the affected asset, when the restriction was applied and the observation used to confirm its effect.

The Outlook sources also recommend actions for affected accounts. The reviewed text leaves the result of those actions unspecified. The MOVEit material is more explicit on one part of this task. N34362-S005 identifies a password-reset success indication and follow-up work for dependent services. A successful reset still leaves the status of existing sessions as a separate question.

## What a recovery result covers

The Outlook audit can identify items chosen for cleanup. The PAN-OS material addresses a broader restoration decision under an assumption of root access. Treating the two evidence scores of 3 as equivalent levels of recovery would obscure the difference in scope. In a handoff, the reviewer should be able to tell exactly which items, systems or credentials a result covers.

The same issue arises when documentation is unavailable. For Log4j, the referral in L04 does not describe a recovery action in the scored text. The [source review](../research-notes/final-source-disposition.md) records which linked materials remain unassessed. No conclusion about their contents follows from the zero in the primary table.

## From verification to a decision

![Of five cases, five contain a remediation action, four identify verification evidence, two support a technical transition and none meet the administrative closure criterion.](figures/closure-evidence-comparison.png)

*Figure 3. These are separate readings of the guidance. The five cases did not pass through a measured sequence of operational stages.*

The most consequential gap concerns the decision owner. The historical PAN-OS and MOVEit records connect assessments with a change in the technical response. Neither identifies the authority and criteria required under the narrower administrative definition. The [sensitivity checks](final-sensitivity-analysis.md) also show how dependent the technical finding is on past observations.

A useful closure record should let the next reviewer distinguish three statements. The team verified a particular change. The investigation reached a stated conclusion within a defined period. A named person accepted any remaining uncertainty. Each statement needs its own basis.

## Reproducing the counts

Use the [primary CSV](../data/pilot-records-2026-11-21.csv) and group by `category`. For the first two columns count distinct `case_id` values separately where `actionability > 0` or `evidence_specificity > 0`, respectively. For the last two, retain rows satisfying `actionability >= 2 AND evidence_specificity >= 2` before counting rows and distinct cases. The separate MOVEit guide contributes no rows to this table.
