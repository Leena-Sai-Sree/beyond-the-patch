# What evidence supports closing a vulnerability case?

Literature review · December 12, 2026

A vulnerability ticket may contain a version number, an installation date and the result of a successful scan. A colleague reopening that ticket six months later could probably tell whether the update was installed. Could they also tell whether anyone examined the period before installation, or why the team decided to end its investigation?

That second question brings together two bodies of work. Patch management describes the change made to a system. Incident response considers what happened to the system and how the organization decided it could return to normal operations.

## What an update can establish

Souppaya and Scarfone (2022) include verification in the work of managing enterprise patches. For a reviewer, the distinction between a release announcement and a local observation is important. A vendor can identify the release containing a fix. The organization still needs a way to establish which release is running on the affected asset.

Nelson and colleagues (2025, pp. 34–35) address a related decision in their discussion of recovery. They describe checks on restored systems, criteria for completing recovery, documentation and communication. Read together, the two publications help explain why the same organization might reasonably mark an update as complete while keeping an investigation open.

That division of responsibility also affects how an advisory should be judged. A document written to help an administrator deploy a change may be quite useful for that purpose even if it leaves responsibility for ending an incident to a separate process.

## Where responders find the relevant detail

Imtiaz, Khanom and Williams (2021) examined 499 advisory and release pairs drawn from 350 advisories. Their study of open-source packages found variation in where security fixes were documented. For someone reviewing a vulnerability, the route from an advisory to a release or a separate procedure can determine which instructions they see. This is why the present study records the location of an instruction and distinguishes an unavailable destination from a document that was read and found to be silent.

Access to detail is only part of the problem. In a study involving 67 students and 16 vulnerabilities, Allodi and colleagues (2018) found that the value of additional information varied across CVSS scoring tasks. Their participants were assessing severity, so the results cannot establish how experienced responders make closure decisions. The useful parallel is the dependence of a detail’s value on the question being asked.

The Outlook case offers an example. A mailbox audit file can guide the selection of items for cleanup. The same file tells the reviewer little about the update installed on a workstation. Describing the purpose of the file alongside its score preserves that distinction.

## What the next reviewer needs to know

Grispos, Glisson and Storer (2019) studied 188 investigation records, organizational documents and 15 interviews in one financial organization. Inconsistent dates, ambiguous fields and incomplete conclusions made it difficult to reconstruct aspects of the investigations. The study describes one setting, but it raises a practical question for the design of a closure record. Can a later reader follow the reasoning from an observation to the decision?

In the [Print Spooler example](../deliverables/closure-review-record-december.md), the recorded settings show that particular restrictions were in place when checked. The next reviewer would need a separate account of the period before the change. If the relevant logs were unavailable, the record should explain what could still be established and who took responsibility for the remaining uncertainty.

## Scope of this review

These five publications informed the distinction between completing a technical task and documenting the grounds for closing a case. The five-case comparison examines how far a reader can follow that reasoning in selected official guidance. The proposed review record is one possible application of the findings.

The [November appraisal](related-work-appraisal-2026-11-21.md) documents the reading behind this targeted review. It covered the publication record and abstract of SP 800-40 Rev. 4, the recovery sections of SP 800-61 Rev. 3 and the methods, findings and limitations of three research papers. The five works provide context and were excluded from the scored case documents. This synthesis makes no claim to exhaust the literature.

## References

- Souppaya, M., & Scarfone, K. (2022). [Guide to Enterprise Patch Management Planning: Preventive Maintenance for Technology](https://doi.org/10.6028/NIST.SP.800-40r4). NIST SP 800-40 Rev. 4.
- Nelson, A., Rekhi, S., Souppaya, M., & Scarfone, K. (2025). [Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile](https://doi.org/10.6028/NIST.SP.800-61r3). NIST SP 800-61 Rev. 3.
- Allodi, L., Banescu, S., Femmer, H., & Beckers, K. (2018). [Identifying Relevant Information Cues for Vulnerability Assessment Using CVSS](https://doi.org/10.1145/3176258.3176340). CODASPY.
- Imtiaz, N., Khanom, A., & Williams, L. (2021). [Open or Sneaky? Fast or Slow? Light or Heavy? Investigating Security Releases of Open Source Packages](https://arxiv.org/abs/2112.06804v1). Preprint, version 1.
- Grispos, G., Glisson, W. B., & Storer, T. (2019). [How Good is Your Data? Investigating the Quality of Data Generated During Security Incident Response Investigations](https://arxiv.org/abs/1901.03723). HICSS-52, author version.
