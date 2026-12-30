---
name: statistical-analysis-playbook
description: Turn an explored analytical question into an agreed statistical approach, run it with checks, and state what the evidence supports.
owner: "Author review pending"
status: draft
---

# Statistical Analysis Playbook

Use this playbook when a result will support a claim, such as an estimate, a comparison, or a relationship. Skip it for counts and descriptive views already established during exploration.

## Inputs

Reuse settled definitions, decisions, and evidence that still apply. Record the paths or versions used.

| Reference | Use |
|---|---|
| Analysis plan, investigation and exploration records | The question, earlier decisions, known data issues |
| Business and team context | Intended use, decision owners, data handling |
| Data dictionary and metric registry | Field meanings, definitions, reviewed calculations |
| [Shared checks](../../../cascade_goods/execution/checks/README.md) | Reviewed queries for confirming which records count and that tables join correctly |
| Analytical standards | Tools, random seed, number formats, charts |

If context is missing, say which work depends on it and continue with the rest.

## Workflow

Follow the [rules](rules.md) throughout. Act as a critical thought partner, and challenge a method or hypothesis that does not fit the evidence.

1. Plan with [statistical-planning](skills/statistical-planning/SKILL.md). Stop for approval of `statistical_plan.md`.
2. Analyze with [statistical-analysis](skills/statistical-analysis/SKILL.md). Record results in `statistical_findings.md`.
3. Review the findings with the data scientist and agree the next step.

### Approvals

- Share a short plan before any work that touches the data: the question, the work, the views you expect to show, and the input needed. Wait for the go-ahead.
- One reply can approve both the statistical plan and running it. If the reply doesn't clearly approve the plan, ask before running it.
- Within the approved scope, make routine choices without asking again.
- If something consequential changes, pause the affected work. Explain what changed, why it matters, and what you recommend.
- If an independent review is requested, use the [analytical reviewer](../../../cascade_goods/execution/agents/analytical_reviewer.md) separately from the analysis, with the [checklist](run_checklist.md) as guidance. The data scientist makes the final call. Record how each finding was addressed.

## Reporting

- **Records:** decisions live in the plan and findings files. The report and chat summarize them.
- **Report:** add sections to the run's single `report.html`, using the shared [template](../../chapter_04/data-investigation-and-exploration-playbook/skills/data-investigation/assets/report.html) and optional [script](../../chapter_04/data-investigation-and-exploration-playbook/skills/data-investigation/scripts/build_report.py). Lead with the estimate and what it means. Use aggregates only.
- **Chat:** one screen in plain language, with the answer, the view that matters most, and a link to the report. Flag each item 🔴 if it blocks the next step, 🟡 for a caveat or open question, or ✅ if fine. Ask only for decisions that block the next step, with a recommendation.

Done when the question is answered, found inconclusive, or stopped with a recorded reason, and the data scientist has reviewed the findings. An inconclusive result is a valid outcome.
