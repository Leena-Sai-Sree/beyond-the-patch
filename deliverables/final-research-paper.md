# Beyond the Patch

## Evaluating Evidence Requirements for Closing Known-Exploited Vulnerabilities

Leena Sai Sree Maridi | School for Professional Studies, Saint Louis University

December 12, 2026

### Abstract

A team that verifies an update can still face an unresolved question about earlier access to the affected system. This exploratory study examines how official guidance supports decisions after possible exploitation. Five vulnerabilities from the CISA Known Exploited Vulnerabilities catalog supplied the scenarios. The analysis scored actionability and evidence specificity separately across seven response tasks, yielding 259 records from 37 case and document-version combinations. All five source sets described a remediation action. Four identified evidence relevant to verification. In two cases, PAN-OS and MOVEit Transfer, the historical records linked follow-up checks to a technical response decision. Neither original document was preserved in full. Restricting the analysis to the 22 units with original captures removed both findings. No primary source set met a separate requirement for administrative authorization. The proposed review record distinguishes the change observed on an asset from the investigation conclusion and the decision to accept residual risk.

### The closure question

A print server passes its policy check. An administrator can now document the setting, the asset and the time of the observation. Suppose the investigation concerns activity from the week before the change. What does that same observation establish about the earlier week? Very little. Yet the evidence for both decisions may end up attached to a single ticket.

This study asks how far the reviewed documents support closure, which response actions they describe, how the detail varies across publishers and what a later reviewer would need to reconstruct the decision. The unit of interest is the guidance available for a particular decision. Incident outcomes fall outside this design.

Keywords | vulnerability management, incident response, patch verification, evidence quality

## Related work

Patch-management guidance provides the remediation side of the problem. [NIST SP 800-40r4](https://doi.org/10.6028/NIST.SP.800-40r4) includes verification within the patch-management process. General incident-recovery guidance separately addresses restoration, completion and documentation. [NIST SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3) provides relevant background for those decisions.

Research on vulnerability communication shows why information should be evaluated against its intended task. [Allodi and colleagues](https://doi.org/10.1145/3176258.3176340) study the relationship between information cues and CVSS assessment accuracy. [Imtiaz and colleagues](https://arxiv.org/abs/2112.06804) examine security-release documentation. Neither study measures compromise-response closure, but both offer relevant approaches to inspecting the content supplied to a reader.

Incident records also require clear meanings. [Grispos and colleagues](https://arxiv.org/abs/1901.03723) investigate data-quality problems in one organization's response process. Their setting differs from public advisories, but the distinction between recording an action and recording a usable conclusion is relevant here. The accompanying [appraisal](../research-notes/related-work-appraisal-2026-11-21.md) documents the material inspected and limits of transfer. This is a scoped literature review rather than a systematic search.

The [literature appraisal](../research-notes/related-work-appraisal-2026-11-21.md) documents the five selected works and sections inspected. This targeted review provides background. None of these publications contributed scored case observations.

### Why the decision matters

A fixed version number in a bulletin tells a reviewer what to look for. A reading taken on a local asset establishes what was present at the time of the check. An investigation of unauthorized activity concerns a different time window. Collapsing these observations into a single completion field can hide what the reviewer still needs to learn.

The study therefore distinguishes technical disposition, meaning a justified change in the state of the response, from administrative closure, meaning the authorized decision to end the case. A service can return to use while an inquiry about earlier disclosure continues.

## Method

### Case selection and scenarios

The five cases come from the existing purposive pilot selected using the retained October 28, 2026 KEV snapshot. They cover a network security appliance, managed file transfer, a mail client and server environment, a Windows service and an application library. The small, purposive sample does not support prevalence estimates for KEV or comparisons of vendors as populations.

Each case has a defined successful-exploitation scenario. PAN-OS assumes interactive root access to a locally managed virtual firewall. MOVEit assumes successful exploitation of self-managed Transfer with unauthorized changes and possible file disclosure. Outlook assumes unauthorized mailbox access following credential exposure. Print Spooler assumes SYSTEM execution on a member print server. Log4j assumes code execution as a Linux application's service account. These different capabilities matter to the response tasks under review. They are assumptions used to inspect guidance, not observations from incidents.

### Sources and version policy

Eligible material includes vendor advisories and implementation documents, government or CSIRT guidance and compatible official documents reached through the recorded source routes. Source boundaries and decisions are retained at document level. A linked procedure is not treated as if it appeared in the referring advisory.

The analysis preserves the source observations made between October 28 and November 14. November 21 is the synthesis date. It is not a replacement source cutoff. This review combines the available dated series for exploratory comparison. It does not present them as a common-date survey of all guidance.

The resulting primary dataset has 259 category records from 37 case and document-version units. Of these, 231 are inherited pilot rows and 28 are new records from four retained November 14 sources. Seven extortion-scenario MOVEit rows remain separate. Exact raw versions or the retained KEV snapshot are available for 22 scored units. Another 15 lack the exact original raw source. Related editions and a KEV entry used in more than one case are not independent corroboration.

The [selection log](../data/pilot-candidate-selection-log.md) records seven candidates and two eligible Citrix alternatives. Familiarity and ease of discovery influenced the shortlist. The separate 20-case extension records initial observations only. All case counts below use five as the denominator.

## Coding and comparison

One record represents a document version, CVE and response category. The seven tasks cover exposure (E1), investigation (E2), containment (E3), credentials and sessions (E4), recovery (E5), verification (E6) and disposition (E7). All seven categories are relevant to the stipulated primary scenarios. A document's silence is therefore a coverage observation, not a reason to declare the category inapplicable.

Actionability and evidence specificity use separate 0–3 scales. The first describes the operational detail of an instruction. The second describes the evidence named and whether the text connects it to verification or a decision. The analysis reports separate maxima with their sources. It does not average or sum the scales.

Facet distinctions preserve meaning within a category. Encryption of stored secrets differs from replacement of exposed credentials. A mitigation check differs from an installed-build check. E7 distinguishes a technical response conclusion, treatment of uncertainty and administrative authorization.

Earlier researcher decisions are applied through a separate log. The accepted MOVEit E7 revision changes its historical 0/0 to technical-disposition 2/3. The accepted Log4j E5 correction removes credit for a general incident-response referral that supplies no recovery action in the document itself. Original values remain available. On December 4 the researcher accepted the Log4j correction. The [December review](../analysis/pilot-coding-review-december.md) documents the four additional source grids and the scope of verification.

![research methodology flowchart](../analysis/figures/research-methodology-flowchart.png)

The [methodology](../methodology/final-research-methodology.md) and [dictionary](../data/final-data-dictionary.md) define the scales and fields. Each source identifier is local to its case.

## Results

A/E denotes the highest actionability score followed by the highest evidence-specificity score for that case and category. The two values may come from different documents or facets. The table describes the included sets and is not a response-completeness score.

| Case | E1 | E2 | E3 | E4 | E5 | E6 | E7 |
|---|---|---|---|---|---|---|---|
| PAN-OS | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 | 3/3 | 2/3 |
| MOVEit | 2/2 | 3/3 | 2/0 | 3/3 | 3/3 | 2/2 | 2/3 |
| Outlook | 1/2 | 3/3 | 2/0 | 2/0 | 3/3 | 1/0 | 0/0 |
| Print Spooler | 3/3 | 0/0 | 3/3 | 0/0 | 0/0 | 3/3 | 0/0 |
| Log4j | 2/3 | 2/3 | 3/2 | 0/0 | 0/0 | 2/3 | 0/0 |

The [comparison appendix](../analysis/pilot-comparison-2026-11-21.md) identifies every source attaining a maximum. The [source register](../data/pilot-source-register-2026-11-21.csv) links those identifiers to URLs and retained versions.

![evidence coverage heatmap](../analysis/figures/evidence-coverage-heatmap.png)

A maximum can describe a single task. The evidence score for Outlook recovery concerns selected mailbox items. It does not establish that the entire environment recovered.

## Case findings

### PAN-OS · CVE-2024-3400

The firewall scenario assumes interactive root access. That assumption makes the timing of evidence collection particularly important. The vendor advisory (S001) describes preserving a support file before an upgrade. Its log guidance helps identify suspicious activity, although an attempt alone does not establish what an attacker accomplished.

The same advisory gives the reviewer a way to check whether a protective measure works. The historical reading of S010 adds a different observation, an assessment of a fresh support file after remediation. This second assessment accounts for the technical disposition finding. The exact original version of S010 is unavailable, so the distinction is easier to trace in the coding record than to verify against the original page.

Identity response illustrates a further limit. S013 describes how to confirm encryption settings. S009 discusses replacing exposed secrets and reissuing certificates. A successful encryption check cannot tell a reviewer which old credentials still work.

### MOVEit Transfer · CVE-2023-34362

The MOVEit material gives responders specific files, logs and download patterns to examine. It also describes cleanup and repeat checks before reopening the service. In the [recorded decision for M34362-007](../data/pilot-decisions-2026-11-21.csv), those checks support a technical transition. The earlier rationale remains useful because it points out that the advisory does not specify who can close the investigation.

That distinction matters when file disclosure is possible. An administrator may have enough information to restore service while the team investigating which files were accessed still has work to do. Nothing in the assumed scenario establishes extortion. The separate guide that addresses it enters only the [sensitivity analysis](../analysis/final-sensitivity-analysis.md).

### Outlook · CVE-2023-23397

The clearest evidence in this case concerns the mailbox. The archived procedure O12 uses an audit file to identify the items selected for cleanup. A reviewer can follow a specific item from the audit to the cleanup decision. This is why recovery scored 3/3.

The software update raises a different question on a different asset. The three initial sources recommend updating the Windows client. The reviewed passages supply no local check of the installed build. Outlook therefore scored 1/0 for verification. A completed mailbox review would leave the client version and the status of affected credentials to be documented separately.

## Verification and investigation

### Print Spooler · CVE-2021-34527

In the member-server scenario, P05 and P06 describe how to check printing restrictions after a change. Their specificity makes the result particularly easy to misread. A current registry value can establish which restriction applies now. It tells a reviewer little about activity before the restriction took effect.

The scenario assumes execution with SYSTEM privileges. None of the six included units earned investigation or recovery credit for that scenario. P06 includes a reporting obligation, but the subject of that report is deployment of required controls. The report does not decide whether the individual server investigation can end.

### Log4j · CVE-2021-44228

The joint advisory L04 asks responders to identify affected assets and examine account and configuration changes. It also connects checks using more than one method with a decision about whether mitigation worked. That connection accounts for the evidence score of 3 in verification.

The same document directs readers elsewhere for incident response. The [December coding review](../analysis/pilot-coding-review-december.md) records why that referral earned no recovery credit. The linked procedures may contain additional instructions. Their absence from the scored material limits what can be concluded about recovery guidance for the application.

### Containment and identity response

MOVEit and Outlook account for the entire difference between the containment bars. Both source sets describe access restrictions. Neither specifies a confirmation artifact for containment in the passages scored. A practical response record could capture the affected asset, when the restriction was applied and the observation used to confirm its effect.

The Outlook sources also recommend actions for affected accounts. The reviewed text leaves the result of those actions unspecified. The MOVEit material is more explicit on one part of this task. N34362-S005 identifies a password-reset success indication and follow-up work for dependent services. A successful reset still leaves the status of existing sessions as a separate question.

## How often do instructions identify evidence?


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

![actionability vs specificity](../analysis/figures/actionability-vs-specificity.png)

## Sensitivity to the decision rule

### Require administrative authorization

The original analysis credited a technical transition when an assessment after remediation supported a decision to change or end the technical response. Two records met that interpretation.

| Record | Basis for technical credit | Limit |
|---|---|---|
| PAN-OS P3400-042 | A fresh support-file assessment following remediation | The assessment does not identify a formal closing authority. |
| MOVEit M34362-007 | Cleanup checks and verification associated with reopening the service | The checks leave the decision to close the investigation unspecified. |

The [decision log](../data/pilot-decisions-2026-11-21.csv) preserves the earlier MOVEit judgment of 0/0 and the revision to 2/3. Reopening a service alone would not qualify. The recorded decision credits the checks that precede reopening. This is an interpretive choice, particularly where suspected disclosure remains unresolved.

Keeping all 37 units but requiring an explicit administrative decision reduces the count from **two cases to zero**. The absence of that instruction in a source set says nothing about the internal approval process an organization may have used.

### Omit the original PAN-OS article S010

The historical observation for S010 remains available in the research record, but the original page was not captured in full. Removing all seven rows for that source leaves 252 rows. MOVEit is then the only case retaining technical disposition credit.

The PAN-OS verification score remains 3/3. S001 still describes how to check a protective measure. The specific support for checking the installed build supplied by S010 disappears. This is an instance where the maximum stays constant even though a reviewer loses a useful check.

### Add the MOVEit extortion scenario separately

The primary scenario permits possible disclosure without assuming an extortion demand. Under the additional scenario, the [seven guide records](../data/moveit-sensitivity-records-2026-11-21.csv) add one document to the twelve MOVEit units. The [recalculation](../data/moveit-sensitivity-summary-2026-11-21.csv) therefore covers 13 units and 91 rows for this case alone.

| Task | Primary MOVEit | With guide | What changed |
|---|---:|---:|---|
| Containment | 2/0 | 3/0 | Page 21 gives an ordered sequence and fallback. It identifies no observation confirming isolation. |
| Disposition | 2/3 | 2/3 | Page 26, step 18, introduces a designated authority and criteria for ending the incident. The guide itself scores 2/1 for that role. |

The other five category maxima stay the same. The administrative role is the most important addition for the closure question, yet it is invisible in the maximum because the technical assessment already scored higher for evidence specificity. The guide remains outside the primary five-case count.

## Sensitivity to source availability


The December check applies the same capture rule to every case. The definition of technical disposition remains fixed.

![Two cases support a technical transition in the historical comparison, one after removing S010, and zero when original captures are required.](../analysis/figures/sensitivity-analysis.png)

* Each comparison retains five cases. Removing documents changes the amount of evidence available within each case.*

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

## Discussion

A reviewer who sees a 3/3 for verification still needs to know what was checked. A registry reading can confirm that a printing restriction took effect. The same reading tells the reviewer little about activity on the server before the change. Keeping those elements together prevents a detailed instruction for one function from being mistaken for complete incident response.

The proposed [closure review record](closure-review-record-december.md) follows this approach. It asks the reviewer to distinguish exposure assessment, investigation, containment, identity response, recovery and remediation verification before recording technical disposition and authorization. The additional evidence fields are research recommendations derived from the observed boundaries. They are not presented as requirements stated uniformly by the reviewed sources.

The checklist should also preserve uncertainty. Missing telemetry may prevent a strong conclusion even when the patch is verified. Whether a case can close under those circumstances depends on the organization's decision process and the recorded acceptance of remaining risk. The pilot does not establish a universal minimum evidence threshold for declaring an asset uncompromised.

### Consistency across sources

In the Print Spooler case, Microsoft guidance and the federal directive both help establish that the intended restrictions apply. The directive also calls for completion reporting. The subject of that report is deployment. Treating it as permission to end a compromise investigation would transfer the meaning of the evidence from one decision to another.

Differences also occur within a single publication. The joint Log4j advisory explains how to assess mitigation while referring the reader elsewhere for incident response. A source may assume the reader has an organizational response plan. The design cannot separate that possibility from incomplete retrieval or differences in editorial practice.

### A proposed record for handoffs

The vulnerability analyst should identify the asset, expected result and observed change, with a timestamp and evidence reference. The incident lead can then state the time window investigated, sources consulted and gaps that affect the conclusion. Where identity or recovery work remains, record its owner and review date.

The person authorized to close the case should be able to see the technical recommendation alongside unresolved questions. Where policy permits accepting residual risk, record whose decision it was, why it was acceptable and which new observation would trigger a review.

## Limitations

The five scenarios differ in deployment and assumed attacker capability. Their source sets differ in size, date and retrieval coverage. The comparison therefore cannot isolate whether a difference comes from publisher practice, document purpose, scenario choice or source discovery.

Some relevant direct links remain unreviewed or inaccessible. This particularly limits negative findings for recovery and closure. Exact original raw versions are unavailable for 15 scored units, including the PAN-OS source supporting its technical closure maximum. The package shows that dependency rather than hiding it behind an aggregate result.

Independent coding agreement was not measured. Structural validation and targeted review cannot establish whether another reviewer would interpret every passage in the same way.

No response procedure was executed against a production or laboratory asset for this synthesis. Detection accuracy, operational effectiveness, user understanding and improved closure decisions were not measured. The checklist therefore remains a proposal for later evaluation.

### Future work

A follow-up study could preserve each version at collection, have two reviewers code a common subset independently and test whether the record helps another analyst reconstruct the decision. A useful outcome would be the proportion of reviewers who identify missing evidence before accepting a proposed closure.

## Conclusion

The practical question is whether someone can tell exactly what a successful check established. A team may have sufficient grounds to restore a service while it continues to investigate earlier access. A closure record should preserve both conclusions and identify who took responsibility for what remained uncertain.

## References and supporting records

Souppaya, M., and Scarfone, K. (2022). [Guide to Enterprise Patch Management Planning: Preventive Maintenance for Technology](https://doi.org/10.6028/NIST.SP.800-40r4). NIST SP 800-40r4.

Nelson, A., Rekhi, S., Souppaya, M., and Scarfone, K. (2025). [Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile](https://doi.org/10.6028/NIST.SP.800-61r3). NIST SP 800-61r3.

Allodi, L., Banescu, S., Femmer, H., and Beckers, K. (2018). [Identifying Relevant Information Cues for Vulnerability Assessment Using CVSS](https://doi.org/10.1145/3176258.3176340). CODASPY.

Imtiaz, N., Khanom, A., and Williams, L. (2021). [Open or Sneaky? Fast or Slow? Light or Heavy? Investigating Security Releases of Open Source Packages](https://arxiv.org/abs/2112.06804). arXiv:2112.06804v1, preprint version reviewed.

Grispos, G., Glisson, W. B., and Storer, T. (2019). [How Good is Your Data? Investigating the Quality of Data Generated During Security Incident Response Investigations](https://arxiv.org/abs/1901.03723). HICSS-52, author version reviewed.

CVE-source references are retained in the [37-unit source register](../data/pilot-source-register-2026-11-21.csv). Record-level reasons, original scores and review status are in the [primary dataset](../data/pilot-records-2026-11-21.csv). The [analysis plan](../methodology/pilot-analysis-plan-2026-11-21.md) explains the present scope without replacing the historical protocol.

The [project repository](https://github.com/Leena-Sai-Sree/beyond-the-patch) includes the [source decisions](../research-notes/final-source-disposition.md) and [answers to the four questions](../analysis/research-question-findings.md).
