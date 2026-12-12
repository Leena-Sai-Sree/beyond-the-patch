# What a verified fix tells the reviewer

Beyond the Patch · Comparative analysis · December 12, 2026

The print server and the firewall both scored 3/3 for remediation verification. On the print server, a reviewer could inspect a policy setting. On the firewall, a reviewer could check whether a protective measure behaved as expected. Only the firewall source set also described a follow-up assessment that could inform a decision about the compromise investigation. The difference lies in what was checked and which decision followed.

## Reading the comparison

The [five scenarios](../methodology/final-research-methodology.md) assume that exploitation occurred. They differ in the access obtained and the systems involved. The study compares published guidance for those scenarios. It does not describe five observed incidents.

Each cell below shows **actionability / evidence specificity**. Both scales run from 0 to 3. Each value is the highest recorded for that case and task. Different documents may supply the two values. The [category summary](../data/pilot-category-summary-2026-11-21.csv) lists every source tied for a maximum.

| Case | Units | Exposure | Investigation | Containment | Identity | Recovery | Verification | Disposition |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PAN-OS | 10 | 3/3 | 3/3 | 3/3 | 3/3 | 2/3 | 3/3 | 2/3 |
| MOVEit | 12 | 2/2 | 3/3 | 2/0 | 3/3 | 3/3 | 2/2 | 2/3 |
| Outlook | 4 | 1/2 | 3/3 | 2/0 | 2/0 | 3/3 | 1/0 | 0/0 |
| Print Spooler | 6 | 3/3 | 0/0 | 3/3 | 0/0 | 0/0 | 3/3 | 0/0 |
| Log4j | 5 | 2/3 | 2/3 | 3/2 | 0/0 | 0/0 | 2/3 | 0/0 |

![Evidence specificity by task and case. The table above supplies the numeric values.](figures/evidence-coverage-heatmap.png)

*Figure 1. The shading represents the second number in each pair. A zero means the included text supplied no qualifying evidence for that task. Unread documents received no score.*

## PAN-OS · CVE-2024-3400

The firewall scenario assumes interactive root access. That assumption makes the timing of evidence collection particularly important. The vendor advisory (S001) describes preserving a support file before an upgrade. Its log guidance helps identify suspicious activity, although an attempt alone does not establish what an attacker accomplished.

The same advisory gives the reviewer a way to check whether a protective measure works. The historical reading of S010 adds a different observation, an assessment of a fresh support file after remediation. This second assessment accounts for the technical disposition finding. The exact original version of S010 is unavailable, so the distinction is easier to trace in the coding record than to verify against the original page.

Identity response illustrates a further limit. S013 describes how to confirm encryption settings. S009 discusses replacing exposed secrets and reissuing certificates. A successful encryption check cannot tell a reviewer which old credentials still work.

## MOVEit Transfer · CVE-2023-34362

The MOVEit material gives responders specific files, logs and download patterns to examine. It also describes cleanup and repeat checks before reopening the service. In the [recorded decision for M34362-007](../data/pilot-decisions-2026-11-21.csv), those checks support a technical transition. The earlier rationale remains useful because it points out that the advisory does not specify who can close the investigation.

That distinction matters when file disclosure is possible. An administrator may have enough information to restore service while the team investigating which files were accessed still has work to do. Nothing in the assumed scenario establishes extortion. The separate guide that addresses it enters only the [sensitivity analysis](final-sensitivity-analysis.md).

## Outlook · CVE-2023-23397

The clearest evidence in this case concerns the mailbox. The archived procedure O12 uses an audit file to identify the items selected for cleanup. A reviewer can follow a specific item from the audit to the cleanup decision. This is why recovery scored 3/3.

The software update raises a different question on a different asset. The three initial sources recommend updating the Windows client. The reviewed passages supply no local check of the installed build. Outlook therefore scored 1/0 for verification. A completed mailbox review would leave the client version and the status of affected credentials to be documented separately.

## Print Spooler · CVE-2021-34527

In the member-server scenario, P05 and P06 describe how to check printing restrictions after a change. Their specificity makes the result particularly easy to misread. A current registry value can establish which restriction applies now. It tells a reviewer little about activity before the restriction took effect.

The scenario assumes execution with SYSTEM privileges. None of the six included units earned investigation or recovery credit for that scenario. P06 includes a reporting obligation, but the subject of that report is deployment of required controls. The report does not decide whether the individual server investigation can end.

## Log4j · CVE-2021-44228

The joint advisory L04 asks responders to identify affected assets and examine account and configuration changes. It also connects checks using more than one method with a decision about whether mitigation worked. That connection accounts for the evidence score of 3 in verification.

The same document directs readers elsewhere for incident response. The [December coding review](pilot-coding-review-december.md) records why that referral earned no recovery credit. The linked procedures may contain additional instructions. Their absence from the scored material limits what can be concluded about recovery guidance for the application.

## What the cases have in common

A reviewer can often identify a well-specified check for a particular change. The harder question is how far the result travels. The print policy, mailbox audit and mitigation check each support a different conclusion. Preserving the scope of the check is especially important when one team restores service and another decides whether the incident can close.

The [evidence gaps](evidence-gap-analysis.md) identify which decisions need additional support. The [answers to the research questions](research-question-findings.md) explain how the observations inform the proposed closure record.

Source identifiers refer to the [source register](../data/pilot-source-register-2026-11-21.csv). The [259 coding records](../data/pilot-records-2026-11-21.csv) retain the passage locations, rationales and earlier scores.
