# Beyond the Patch 
 
## Evaluating Evidence Requirements for Closing Known-Exploited Vulnerabilities

A patch ticket can show that a server setting changed. What would a second reviewer need to know about activity before the change? This study examines how far published guidance helps that reviewer decide whether an investigation can end.

[Read the paper](deliverables/final-research-paper.pdf) · [One-page summary](deliverables/executive-summary.pdf) · [Accessible text and tables](deliverables/final-research-paper.md)

| Project detail | Information |
|---|---|
| Researcher | Leena Sai Sree Maridi |
| Role | Graduate Researcher |
| Institution | Saint Louis University |
| School | School for Professional Studies |
| Supervisor | Maria Weber, Program Director of Cybersecurity |
| Appointment period | October 5–December 18, 2026 |
| Research status | Five-case study and supporting materials prepared December 12, 2026 |

## Findings

All five source sets recommend a remediation action. Four identify evidence relevant to checking a fix. Two connect a check to a technical response decision. None of the five meets the narrower criterion for formal authorization to close an investigation.

**Both technical findings depend on unavailable original captures.** Excluding the PAN-OS S010 observation leaves one case. Restricting the comparison to the 22 preserved case and document combinations leaves none. The restricted comparison removes much of the MOVEit and Outlook material. It cannot establish what guidance was absent from the original publications.

![Coverage by type of decision in the five source sets](analysis/figures/closure-evidence-comparison.png)

The [case comparison](analysis/final-comparative-analysis.md), [evidence gaps](analysis/evidence-gap-analysis.md) and [sensitivity analysis](analysis/final-sensitivity-analysis.md) explain the results.

## Research questions

1. To what extent does official guidance for selected known-exploited
   vulnerabilities provide actionable evidence requirements for
   determining whether remediation can transition to closure after
   possible prior exploitation?
2. What post-exploitation actions are recommended, including
   investigation, containment, credential and session response,
   recovery, and verification?
3. How consistently are these actions and their associated evidence
   requirements communicated across vendors and official cybersecurity
   organizations?
4. What evidence-oriented closure criteria can be derived from the
   reviewed guidance to support vulnerability-management, SOC, and
   GRC workflows?

[Findings by question](analysis/research-question-findings.md)

## Scope and method

The five cases cover PAN-OS, MOVEit Transfer, Outlook, Windows Print Spooler and Log4j. Each scenario assumes successful exploitation to define the response tasks. The study evaluates dated guidance. It makes no determination about compromise on real systems.

The [source register](data/pilot-source-register-2026-11-21.csv) contains 37 case and document combinations. Scoring each across seven tasks produced [259 records](data/pilot-records-2026-11-21.csv) and [35 case summaries by task](data/pilot-category-summary-2026-11-21.csv). Actionability and evidence specificity each range from 0 to 3. The highest scores for a task can come from different documents. The evidence gap analysis also counts records that reach at least 2 on both scales together.

The [seven MOVEit extortion records](data/moveit-sensitivity-records-2026-11-21.csv) belong to a separate scenario. [Twenty additional CVEs](data/expansion-source-observations-2026-12-05.csv) have preliminary observations only. Neither group enters the five-case totals.

- [Research methodology](methodology/final-research-methodology.md) and [data dictionary](data/final-data-dictionary.md)
- [Literature review](research-notes/final-literature-review.md) and [source decisions](research-notes/final-source-disposition.md)
- [Coding review](analysis/pilot-coding-review-december.md) and [validation report](analysis/final-validation-report.md)

## Using the results

The [practitioner guide](deliverables/vulnerability-closure-framework.pdf) illustrates how to document the limits of a check. The [Excel workbook](deliverables/vulnerability-closure-checklist.xlsx) records evidence, outstanding work and decisions. The [review record](deliverables/closure-review-record-december.md) links the questions to the underlying observations.

The [presentation](deliverables/final-research-presentation.pptx) and [poster](deliverables/research-poster.pdf) summarize the comparison. No independent recoding or field trial was conducted. The proposed record cannot establish that a system is free of compromise.

## Reproducing the results

Run these commands from the repository root with Node.js and Python 3.

```sh
node analysis/check-pilot-2026-11-21.mjs
python analysis/check-final-results.py
```

## Project history

The [December 12 summary](weekly-progress/2026-12-12-final-research-summary.md) records the scope of the final analysis. The [December 5 update](December-Research-Update.md), earlier drafts and [weekly records](weekly-progress/) preserve the decisions and open questions at each stage. Institutional records remain subject to the Initiative's designated-system requirements.
