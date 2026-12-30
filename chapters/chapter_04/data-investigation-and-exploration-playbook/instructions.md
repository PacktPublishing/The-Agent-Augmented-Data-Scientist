---
name: data-investigation-and-exploration
description: Assess whether available data supports an analytical question, then explore agreed comparisons and bring evidence back for review.
owner: "Author review pending"
status: draft
---

# Data Investigation and Exploration Playbook

## Purpose and when to use

Use this playbook to investigate an analytical question with a coding agent.

## Inputs and context

Start with a reviewed analysis plan or an agreed question, intended use, permitted work, and review point. Identify the sources and output folder. Reuse settled choices and existing evidence that still applies.

| Reference | Use |
|---|---|
| Business and team context | Intended use, previous decisions, source owners, data handling |
| Data dictionary and source notes | Grain, keys, field meanings, generation and update behavior |
| Metric registry and reviewed queries | Definitions, filters, comparable calculation references |
| Analytical standards | Applicable methods, verification, environment conventions |

Record the paths or versions used. Retrieve available answers before asking questions. If context is missing, identify which work depends on it and continue useful independent checks.

## Workflow and decision boundaries

Read [rules.md](rules.md). Choose the stage that fits the question and the state of the data.

### Plan each round

Before each round of checks or exploration, share a short plan in chat and wait for the data scientist's go-ahead:

- **Question:** the business question in one sentence, and how this round serves it.
- **What you will look at:** the checks or comparisons, the views you expect to produce, and why each could help.
- **Depth:** a recommended depth with a one-sentence reason drawn from the analysis plan and the evidence so far. The data scientist chooses it every round.
  - *Quick look:* baselines, first views, group sizes, and surprises recorded as leads.
  - *Full analysis:* adds follow-ups on leads, competing explanations, sensitivity checks, and uncertainty.
- **Input needed:** choices that materially change the work.

Stay within the agreed plan and depth. Choose routine follow-ups within them without asking again, and propose going deeper as a next step instead of doing it. If a round goes beyond what the analysis plan allows, such as exploring before a review point, say which limit it changes and record the data scientist's agreement in the decision record.

### 1. Assess the data

Use [data-investigation](skills/data-investigation/SKILL.md) to check the question's premise first, then understand sources, assess coverage and field quality, verify joins, and check planned calculations. Create or update `investigation_log.md` using its template.

Present the material limitations, comparisons supported, and decisions needed. Follow the review point in the plan. Exploration can follow at any time.

### 2. Explore the questions

Use [data-exploration](skills/data-exploration/SKILL.md) to establish baselines, examine relevant dimensions, investigate competing explanations, and check whether consequential interpretations hold. Create or update `exploration_findings.md` using its template.

### 3. Review and continue or stop

Present the strongest supported findings, unresolved explanations, and a recommended next step with its purpose. The data scientist reviews consequential choices and agrees the plan for any further round, which resumes from the current evidence.

## Outputs and evidence

Keep the readiness record in `investigation_log.md` and create `exploration_findings.md` when analytical exploration begins. Link reproducible queries or code, tables, charts, source versions, and material decisions. The decision record in the markdown log is authoritative; the report and chat summarize it.

**Report.** Build one `report.html` per run from [the report template](skills/data-investigation/assets/report.html). It opens with the question and a one-screen summary, then gives each group of checks or exploration question a one-line takeaway, a chart or small table, and expandable details linking the full table, query, and evidence. Embed charts so the report is self-contained. Rebuild it after each group of checks so it can be opened mid-run. Exploration adds its sections to the same report. Keep the report in the run folder with aggregate results only. The optional [helper script](skills/data-investigation/scripts/build_report.py) builds the report from one JSON outline per run; exploration adds its sections to the same outline.

**Check before reporting.** Check that each result is internally consistent: parts are no larger than their wholes, counts match their denominators, and totals agree with earlier checks on the same definition and population. Shares of groups that do not overlap should add to 100%, apart from rounding. Shares can exceed 100% when one record can fall in several groups. Investigate any failure before reporting it.

**Chat.** Keep updates to one screen in plain language. Replace plan labels and check IDs with plain words, or explain them where they appear. Flag each item 🔴 if it blocks the next step, 🟡 for a caveat or open question, or ✅ if fine. Show the one or two views that matter most, and link the report. Ask only for decisions that block the next step, giving the options in a sentence and a recommendation. State minor choices as defaults you will use unless the data scientist objects.

Propose reusable improvements to shared context for owner review and keep local decisions with the run.
