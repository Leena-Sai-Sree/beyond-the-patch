# Which sources support the five-case comparison?

Source decisions · December 12, 2026

Two documents account for the technical disposition finding in this study. The PAN-OS article describes a follow-up assessment. The MOVEit advisory describes checks associated with returning the service to use. Both were recorded during the original review, but neither original page was preserved in full. A reader can trace how the passages were scored through the research records, with less ability to check the original wording.

The distinction matters most when interpreting the difference between the full comparison and the smaller set of retained sources.

## Evidence available for each case

The [register](../data/pilot-source-register-2026-11-21.csv) counts a document version once for each case in which it was used. The table distinguishes units with an original capture from units known through earlier observations.

| Case | Included units | Original retained | Original unavailable | Primary rows |
|---|---:|---:|---:|---:|
| PAN-OS | 10 | 9 | 1 | 70 |
| MOVEit | 12 | 1 | 11 | 84 |
| Outlook | 4 | 1 | 3 | 28 |
| Print Spooler | 6 | 6 | 0 | 42 |
| Log4j | 5 | 5 | 0 | 35 |
| **Total** | **37** | **22** | **15** | **259** |

## How the source decisions affect interpretation

### PAN-OS

The historical record for S010 describes a fresh assessment after remediation. That assessment supports a decision about the technical response. The record identifies no person authorized to close the case. Without S010, the remaining material still supports a check on mitigation, but the installed-build check attributed to that article drops out.

The review used the portions of S012 and S013 applicable to a locally managed firewall. S014 supplied no substantive material.

### MOVEit Transfer

The November 3 observations survive primarily as recorded readings of the source pages. Only the KEV entry has a retained original in the primary set. The [revision memo](../analysis/pilot-revision-memo-2026-11-21.md) explains why the checks in N34362-S001 received technical credit despite the absence of formal closure criteria.

The separate guide N34362-S013 names a closing authority in an extortion scenario. The primary case allows for possible file disclosure without assuming extortion. Including the guide in the primary comparison would therefore change the facts of the case.

### Outlook

The three November 9 observations remain in the comparison. Later visits to the same URLs cannot establish what each page contained on November 9. The separately preserved O12 procedure supports decisions about selected mailbox items.

The account, domain and deployment conditions needed for O04 through O07 were uncertain. Routes O08 through O10 did not yield the intended substantive text, and O11 was a general update notice. The [November log](pilot-source-decisions-2026-11-21.md) describes each route. No extra scores were assigned for these materials.

### Print Spooler

P02 and the member-server provisions of P06 apply to the selected deployment. P06 asks the organization to confirm that it applied the specified controls. That confirmation says little about whether the server had already been compromised. The distinction explains why the directive receives credit for a configuration check while its reporting requirement earns no incident-closure credit.

P07 announces the directive. P08 discusses a different service context, and P09 addresses domain controllers. None added a separate observation to the member-server comparison.

### Log4j

The review used L04 as the selected advisory edition. Counting L05 as a second source could give the same advisory undue weight. L02 and L07 contributed their own relevant passages. L06 was inaccessible, and the VMware Horizon conditions in L08 fell outside the Linux application scenario.

One passage in L04 refers the reader to incident-response guidance. The [December review](../analysis/pilot-coding-review-december.md) explains why this passage received no recovery credit. Elsewhere, the advisory describes how to check whether mitigation worked. Those two judgments address different tasks.

## Questions left open by the search

The linked Log4j incident-response procedures and federal playbooks may contain further recovery or closure criteria. Their applicable sections were not established in the recorded review. The review also left the relevance of the NCSC-NL and CERT-NZ material unresolved. For Print Spooler and Outlook, the evidence on hand did not include the substantive Microsoft Security Response Center advisories.

These routes remain unscored. A zero describes the contents of a reviewed document, so assigning one to an unread page would overstate what the study established. This account uses the recorded retrieval history. It makes no claim about whether those pages are accessible today.

## What changes when original captures are required?

The [primary records](../data/pilot-records-2026-11-21.csv) were matched to the register using both case and source identifiers. The two positive technical disposition records are P3400-042 and M34362-007.

| Comparison | Units | Rows | Cases with positive technical E7 |
|---|---:|---:|---:|
| Historical comparison | 37 | 259 | 2 of 5 |
| Omit PAN-OS S010 only | 36 | 252 | 1 of 5 |
| Restrict to retained originals | 22 | 154 | 0 of 5 |

Requiring original captures removes 15 units, including both sources behind the technical finding. It leaves only one source apiece for MOVEit and Outlook. The fall from two cases to zero reflects that loss of coverage. It tells us how much of the finding can be checked against retained versions.

A different comparison keeps all 37 units and asks whether any document explicitly authorizes administrative closure in the primary scenario. None met that criterion. The two zero counts answer different questions and should be reported separately.
