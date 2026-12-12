# Findings by research question

Beyond the Patch · December 12, 2026

The [four research questions](../README.md) concern the point at which a reviewer can move from confirming a fix to deciding that the case can close. The evidence comes from five selected vulnerabilities. The additional 20 cases have initial source observations only and do not enter the results.

## 1. How far does official guidance support a transition from remediation to closure?

All five source sets describe a remediation action. Four identify some evidence relevant to verification, ranging from a named build to a check on a deployed control. The two forms of evidence have different uses. A build number gives the reviewer a target. A recorded check on an asset gives the reviewer an observation to compare with that target.

Only the historical PAN-OS and MOVEit observations connect follow-up checks to a technical response decision. Neither meets the narrower requirement for formal authorization to close an investigation. The original captures behind both technical findings are unavailable. The [sensitivity analysis](final-sensitivity-analysis.md) shows how this affects the result.

The distinction matters when a service can safely resume before an investigation is complete. The person approving the return to service and the person accepting the remaining uncertainty may have different responsibilities.

## 2. Which actions does the guidance recommend after exploitation?

The [case comparison](final-comparative-analysis.md) shows how the assumed access changes the work a responder needs to document. For the firewall, the timing of evidence preservation matters because an upgrade may precede further investigation. For MOVEit, reviewing file activity and checking cleanup bear on different questions about exposure and recovery. In Outlook, a mailbox audit supports decisions about individual items while account security and the client update require separate checks.

Across the five cases, four source sets describe investigation, five describe containment or preventive restrictions, three address identities and three describe recovery. All five contain at least a general remediation instruction. These counts include actions with very different levels of detail. The [evidence gap analysis](evidence-gap-analysis.md) separates instructions from the observations needed to check them.

## 3. How consistent are the instructions and evidence requirements across publishers?

Document purpose accounts for some of the differences a reader encounters. For Print Spooler, Microsoft’s policy guidance (P05) and the federal directive (P06) both support checks on deployed restrictions. The directive also calls for reporting completion. The subject of that report is compliance with the directive. It leaves the individual server investigation unresolved.

Even within one publisher’s guidance, the task matters. Microsoft’s Outlook investigation material (N23397-S001) identifies queries and log fields, while its update instruction in the same record set gives no local installed-build check. In the joint Log4j advisory (L04), guidance on checking mitigation is more specific than the referral to recovery resources.

These examples support a finding of uneven detail across tasks. The comparison cannot isolate the effect of publisher identity. Document collections range from four to twelve units, and the scenarios, intended audiences and availability of historical versions differ. A publisher ranking would imply a level of comparability the design does not provide.

## 4. What should a team record before closing a case?

Consider the member print server. A current policy reading gives the vulnerability analyst a defensible reason to mark a change as verified. The incident reviewer still needs to know what was examined for the period before the change. If the logs do not cover that period, the decision owner needs to see the gap before accepting the remaining risk.

The following entries translate that example into a proposed working record.

| Responsible function | Entry in the record | Decision supported |
|---|---|---|
| Vulnerability management | Asset, exposure period, expected fix or mitigation, observed state, check date and evidence location | Which change has been verified? |
| Security operations | Period investigated, sources examined, findings, missing telemetry and scope of containment | What can be concluded about prior activity and continuing access? |
| System and identity owners | Recovery checks, affected accounts, credentials and sessions, with unresolved actions assigned to an owner | Which parts of recovery are complete? |
| Incident lead | Technical recommendation, supporting observations and any reason to reopen the investigation | Can the response change or end? |
| Designated decision owner | Decision, date, rationale, residual risk and any follow-up deadline | Who accepts the remaining uncertainty? |

The proposed [closure review record](../deliverables/closure-review-record-december.md) gives these entries a practical form. An organization may assign the roles differently. The study did not test whether adopting the record improves outcomes.

## How the evidence was assembled

![Seven candidates led to five cases, 37 case and document-version units, 259 records, 35 category comparisons and four sensitivity checks.](figures/research-methodology-flowchart.png)

*Figure 5. The first three sensitivity checks follow the November plan. The fourth applies the original-capture restriction across all cases.*

The [methodology](../methodology/final-research-methodology.md), [data dictionary](../data/final-data-dictionary.md) and [source decisions](../research-notes/final-source-disposition.md) document how the observations were selected and interpreted. The [literature review](../research-notes/final-literature-review.md) explains why evidence of a change and the grounds for closure were considered separately. The results apply to the reviewed documents and stipulated scenarios. Independent coding agreement and operational effectiveness were not assessed.
