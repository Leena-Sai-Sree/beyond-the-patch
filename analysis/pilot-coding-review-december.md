# December pilot coding review

Four documents account for the 28 records added in November. Each row identifies the passage and explains its two scores. The first measures how clearly the source describes an action. The second measures how precisely it identifies evidence. Both scales run from 0 to 3. Independent agreement was not measured.

## Decision on Log4j recovery

On December 4 the researcher accepted decision R21-01 for L44228-N14-L04-05. L04, IT/cloud step 3.B, calls for incident response and reporting. It gives no recovery action or test of restoration in that passage. The historical 1/0 and derived 0/0 are both preserved. The published primary summary already used 0/0.

## Source checks

### P02 — P34527

Official document: <https://cert.europa.eu/publications/security-advisories/2021-033/>

| Record | Category | Scores | Passage | Coding rationale |
|---|---|---|---|---|
| P34527-N21-P02-01 | E1 | 0/2 | Affected Products; target-CVE summary | The affected Windows products and CVE relationship are named. The target-CVE passage does not supply a local exposure-inspection procedure. |
| P34527-N21-P02-02 | E2 | 0/0 | Whole compatible document | No post-exploitation investigation instruction appears in the target-CVE branch. |
| P34527-N21-P02-03 | E3 | 2/2 | Mitigation / target-CVE Group Policy branch | The policy path and disabled value restrict inbound remote printing. A named setting supports implementation; completed containment or attacker eviction is not verified. |
| P34527-N21-P02-04 | E4 | 0/0 | Whole compatible document | No credential or session response instruction appears in the target-CVE branch. |
| P34527-N21-P02-05 | E5 | 0/0 | Whole compatible document | No eradication, rebuild or restoration instruction appears in the target-CVE branch. |
| P34527-N21-P02-06 | E6 | 2/3 | Recommendations / target-CVE registry checks | The source explicitly requires checking named registry values after the update and explains an insecure setting. Specific steps and decision meaning are present, but no complete local command sequence is supplied. |
| P34527-N21-P02-07 | E7 | 0/0 | Whole compatible document | No evidence-linked compromise-response disposition criterion appears; later-CVE updates and printing availability do not establish closure. |

### P06 — P34527

Official document: <https://www.cisa.gov/news-events/directives/ed-21-04-mitigate-windows-print-spooler-service-vulnerability>

| Record | Category | Scores | Passage | Coding rationale |
|---|---|---|---|---|
| P34527-N21-P06-01 | E1 | 0/1 | Required Actions / Windows host scope | The directive identifies the Windows host scope, including non-domain-controller hosts. No compatible local exposure-assessment action or version-inspection procedure is supplied. The third-party inventory branch is not imported into this locally managed scenario. |
| P34527-N21-P06-02 | E2 | 0/0 | Background; Required Actions | Background exploitation and instructions to report indications do not provide an asset investigation method. |
| P34527-N21-P06-03 | E3 | 3/2 | Required Actions / non-domain-controller options 1 to 3 | The member-host options supply a Group Policy path, values and alternative registry control. These are preventive restrictions; they do not establish eviction of a SYSTEM-level attacker. |
| P34527-N21-P06-04 | E4 | 0/0 | Whole compatible technical branch | No credential or session response instruction appears in the member-host technical branch. |
| P34527-N21-P06-05 | E5 | 0/0 | Whole compatible technical branch | No compromise eradication or restoration procedure appears in the member-host technical branch. |
| P34527-N21-P06-06 | E6 | 2/3 | Required Actions / validate settings | The directive explicitly requires validating deployed registry or policy settings after the specified changes. Observations support a deployment decision; patch-installation verification is not supplied. |
| P34527-N21-P06-07 | E7 | 0/0 | Completion report; Duration; archive notice | CIO completion reporting, directive duration and its later retirement concern vulnerability compliance. They do not conclude that an individual compromised host investigation can close. Federal obligations remain jurisdiction-specific context. |

### L02 — L44228

Official document: <https://cert.europa.eu/publications/security-advisories/2021-067/>

| Record | Category | Scores | Passage | Coding rationale |
|---|---|---|---|---|
| L44228-N21-L02-01 | E1 | 2/2 | Affected Products; Recommendations; Scanning | Check servers for vulnerable Log4j; affected ranges identify the component. External tools are linked, not supplied as an inventory procedure. |
| L44228-N21-L02-02 | E2 | 2/3 | Recommendations; Detection / Application Logs | Named proxy, web and application logs and JNDI-related signatures support investigation. The document relates some application signatures to likely compromise; external rules are not inherited. |
| L44228-N21-L02-03 | E3 | 3/2 | Recommendations; Mitigations / Remove the Vulnerable JNDI Class | The JVM shutdown, backup, class-removal and restart sequence is reproducible at the stated level. The named class is an artifact, but no successful-removal or isolation check is specified. |
| L44228-N21-L02-04 | E4 | 0/0 | Whole compatible document | No credential replacement or session revocation instruction appears in the compatible material. |
| L44228-N21-L02-05 | E5 | 0/0 | Whole compatible document | Analysis for persistent compromise is investigation, not an eradication or restoration procedure. |
| L44228-N21-L02-06 | E6 | 1/2 | Recommendations | A Java-dependent upgrade target is named; no local installation or post-change validation procedure is supplied. |
| L44228-N21-L02-07 | E7 | 0/0 | Whole compatible document | No explicit evidence-based conclusion ending or transitioning compromise response is supplied. |

### L07 — L44228

Official document: <https://github.com/cisagov/log4j-affected-db>

| Record | Category | Scores | Passage | Coding rationale |
|---|---|---|---|---|
| L44228-N21-L07-01 | E1 | 0/1 | README introduction; Software List link | The README identifies an affected-software list but its contents and an asset inspection procedure are not supplied in this document unit. |
| L44228-N21-L07-02 | E2 | 0/0 | Whole captured README | Incident reporting and links to other documents do not supply an investigation procedure or investigation artifacts. |
| L44228-N21-L07-03 | E3 | 2/0 | CISA Mitigation Guidance | Disconnection, network segmentation and WAF options are named. No completion observation or containment-validation evidence is specified. |
| L44228-N21-L07-04 | E4 | 0/0 | Whole captured README | No credential replacement or session invalidation instruction appears in the captured README. |
| L44228-N21-L07-05 | E5 | 0/0 | Whole captured README | No eradication, rebuild or restoration instruction appears in the captured README. |
| L44228-N21-L07-06 | E6 | 1/2 | README introduction | Java-dependent fixed-version targets are named. No installed-build or mitigation validation procedure is supplied. |
| L44228-N21-L07-07 | E7 | 0/0 | Whole captured README | Incident reporting is not a criterion for ending or transitioning compromise response. |

The retained source passages support keeping the four document grids in the exploratory synthesis. In P06, attestation concerns deployment of specified controls. In L02, a search for persistence supports investigation. Neither observation supplies a decision to end a compromise investigation. No additional numerical change was applied in this review.
