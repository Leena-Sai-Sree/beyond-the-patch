# Beyond the Patch

## How the five cases were studied

December 12, 2026

A print server can pass a configuration check while the security team still has an open question about earlier activity on that server. The distinction shaped the central question of this study. When exploitation may have preceded a fix, how far does official guidance take a reviewer toward a decision to close the case?

The study used a structured reading of published guidance. For each document, the review considered the action a responder could take, the evidence that action would produce and the conclusion a reviewer could draw from it. The scenarios supplied a consistent starting point within each case. They describe assumptions about a possible compromise. The study involved no live systems or observed incidents.

### Why these five vulnerabilities?

The [October 28 catalog snapshot](../data/kev-snapshot-2026-10-28.json) established membership in CISA’s Known Exploited Vulnerabilities catalog. The [selection log](../data/pilot-candidate-selection-log.md) records seven candidates with accessible official material. Both Citrix vulnerabilities were eligible, but adding another network appliance would have repeated features already present in the shortlist. The final selection allowed the review to examine a firewall, a file transfer service, an email client, a print server and an application library.

The assumed extent of access mattered as much as the product. For example, the Outlook case assumes access to a mailbox. Extending that assumption to administrator access on the workstation would change the recovery measures a reviewer might expect.

| Case | CVE | Assumed conditions | Boundary |
|---|---|---|---|
| PAN-OS | CVE-2024-3400 | Locally managed VM-Series firewall on 11.1 with interactive root access | Hardware and centrally managed branches excluded |
| MOVEit Transfer | CVE-2023-34362 | Self-managed Windows deployment with unauthorized changes and possible disclosure | Extortion considered separately |
| Outlook | CVE-2023-23397 | Windows client, on-premises Exchange and unauthorized mailbox access after credential exposure | Workstation administrator access unknown |
| Print Spooler | CVE-2021-34527 | Windows Server 2019 member print server with SYSTEM execution | Domain compromise unknown |
| Log4j | CVE-2021-44228 | Linux application using Java 8 and log4j-core 2.14.1 with execution as the service account | Root access unknown |

The sample favors familiar cases with discoverable documentation. It cannot support estimates for the entire catalog. The [20 additional cases](expansion-selection-2026-12-05.md) each have an initial source observation. They remain outside the comparison because the same document review has yet to be completed for them.

### Reading the guidance in context

The sources were observed between October 28 and November 14, 2026. The [November analysis plan](pilot-analysis-plan-2026-11-21.md) brought together 231 existing records and 28 observations from four more documents. Each of the 37 combinations of a case and a document version contributed seven observations, giving 259 rows.

The review kept each instruction with the document that supplied it. For instance, the Log4j advisory directs readers to incident-response guidance. That referral tells a reader where to look next, but the passage itself provides no restoration procedure. A linked document would have to be assessed separately. The [source decisions](../research-notes/final-source-disposition.md) explain where access or compatibility limited that assessment.

The seven categories follow the questions a reviewer would ask about a case. Exposure (E1) identifies affected systems. Investigation (E2) concerns evidence of earlier exploitation. Containment (E3) distinguishes restrictions intended to prevent an attack from actions taken after compromise. Identity response (E4) covers credentials, secrets, tokens and sessions.

Recovery (E5) considers what was removed, rebuilt or restored. Remediation verification (E6) asks which change was actually checked. Disposition (E7) concerns the basis for changing or ending the response, the uncertainty that remains and the authority to close the case. All seven questions were relevant under the stated assumptions, even when a document addressed only one of them.

### Interpreting a score

The Outlook case illustrates why the study used two scales. A recommendation to install the update gives the reader an action. Without a local check or an expected result, it gives the reviewer little basis for deciding whether installation succeeded. The study recorded that passage as 1 for actionability and 0 for evidence specificity.

| Score | Actionability | Evidence specificity |
|---|---|---|
| 0 | No relevant action described | No relevant evidence identified |
| 1 | General instruction | General reference to evidence or verification |
| 2 | Specific step or technique | Named artifact, observation or result |
| 3 | Reproducible procedure with sequence or parameters | Evidence explicitly tied to a check or decision |

By contrast, the archived Outlook cleanup procedure uses a mailbox audit file to determine which items to address. That connection between the evidence and the decision earned 3 on both scales for recovery. The scope of that score ends with the selected items. A reviewer would still need separate evidence about other forms of persistence or misuse of credentials.

### Comparing cases

For each case the analysis kept the highest action score and the highest evidence score in each category, together with every source tied for either value. The two scores sometimes describe different documents. A larger source collection also gives a case more chances to earn a high score. For these reasons the comparison reports the underlying tasks and avoids ranking vendors or adding up the scores.

The first research question compares verification with the evidence for ending a response. The second examines which investigation, containment, identity and recovery actions the documents cover. The third considers differences across sources in light of their audiences, purposes and deployment assumptions. The fourth draws on the gaps between those decisions to propose a [closure review record](../deliverables/closure-review-record-december.md). Its effectiveness in practice remains untested.

One comparison counted only formal authorization as closure. A second omitted the PAN-OS source whose original version was missing. A third examined how the MOVEit findings changed when extortion was assumed. A December comparison also limited the analysis to retained originals. That restriction changes the available evidence substantially, especially for MOVEit and Outlook.

### Checks and limitations

The [December review](../analysis/pilot-coding-review-december.md) covers four additional documents and the accepted Log4j correction. Independent coding agreement was not measured. The [data dictionary](../data/final-data-dictionary.md) explains how to reproduce the calculations. Those checks establish consistency between the rows and summaries. They cannot establish that every relevant document was found or that another researcher would interpret each passage in the same way.
