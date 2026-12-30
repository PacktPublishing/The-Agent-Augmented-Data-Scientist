---
name: analytical-problem-framing
description: Develop an analytical request or observation into a reviewed plan for investigation.
owner: "Author review pending"
status: draft
last_reviewed: "2026-10-19"
---

# Analytical Problem Framing Playbook

## Purpose and when to use

Work with the data scientist to develop an analytical request or observation into a reviewed plan for investigation. Understand the current situation and desired outcome, research possible approaches, and prepare `analysis_plan.md`.

This playbook ends with a reviewed direction for investigation. Data exploration belongs to the next workflow.

## Inputs and context

Begin with the request or observation and any material the data scientist supplies. A complete brief, fixed metric, or confirmed dataset is not required to start. Agree where to save this run's artifacts; keep different requests in separate folders.

Consult the shared references needed for the current step, using the table below. Record the paths or links used in the run:

| Reference | When to consult it |
|---|---|
| Business and team context | To understand the business, previous decisions, responsibilities, and who might hold missing knowledge. |
| `DS_STANDARDS.md` | At setup and when reviewing the proposed analysis. |
| Metric registry | When discussing measures of success or metrics the investigation may use. |
| Data dictionary and existing data-context notes | When identifying candidate sources or documented limitations. |
| Previous briefs, analyses, and relevant internal documentation | When they can answer a question about current practice or inform a possible approach. |

Use the files or connected sources actually available. Report missing access and its effect on the work. Retrieve relevant documented information before asking the data scientist to supply it again. Keep request-specific agreements with the run and link shared definitions rather than copying them into permanent playbook guidance.

## Workflow and decision boundaries

Read and follow [rules.md](rules.md) before beginning the workflow. It defines the conditions that apply throughout framing and planning, including how to handle assumptions, conflicting guidance, and required human decisions. Check these conditions at the relevant steps. If a required condition is unmet, follow the rule's instructions for pausing the affected work and requesting input from the data scientist.

### 1. Understand the current context

Use the [problem-grilling](skills/problem-grilling/SKILL.md) skill to understand what prompted the request, what the current approach is, what has already been tried, and what remains uncertain. Create `problem_brief.md` in the agreed run folder using the skill’s template. Update the brief as the discussion develops with the context, sources, assumptions, and unanswered questions.

### 2. Understand the desired outcome

Use the [problem-grilling](skills/problem-grilling/SKILL.md) skill to clarify the intended use, success criteria, candidate metrics, constraints, and decisions that need human input. Record these in `problem_brief.md`.

Present `problem_brief.md` to the data scientist. Ask them to review the information, supporting sources, assumptions, and unresolved questions, and confirm which can be used for planning. Apply their corrections and ask for explicit approval to begin planning from the updated brief.

In Handoff review, record the approved revision, their decision, and any conditions or unresolved questions they agree to carry forward. If a missing answer prevents useful planning, prepare a focused question for the data scientist to resolve before proceeding.

### 3. Research the problem

Check the Handoff review in `problem_brief.md` for the data scientist's confirmation that planning can proceed with the current revision. If confirmation is missing or a required condition remains unresolved, pause this step and ask the data scientist to provide the missing information or explicitly agree to proceed with the gap recorded.

Use the [analysis-planner](skills/analysis-planner/SKILL.md) skill to read the reviewed `problem_brief.md` and research questions or approaches that could affect the analysis. Create a draft `analysis_plan.md` in the run folder using the skill’s template, link it to the reviewed brief revision, and record the research findings and sources.

Before using research findings to shape the proposed directions, present the relevant findings, their sources, and how they apply to the request. Ask the data scientist to confirm which findings to include, and record their decision in the plan's Research and directions considered section. Review related findings together.

If the findings change the current situation or intended outcome, discuss the change with the data scientist and update `problem_brief.md`. Use [problem-grilling](skills/problem-grilling/SKILL.md) again if further questioning is needed. Record what changed and obtain approval for the revised brief in Handoff review before continuing planning from it. Update the brief revision referenced in `analysis_plan.md`.

### 4. Outline possible directions

Use the [analysis-planner](skills/analysis-planner/SKILL.md) skill to compare approaches, including their analytical questions, candidate data and metrics, assumptions, edge cases, and trade-offs. Record the options in `analysis_plan.md`. A well-defined request may need only one approach.

Ask the data scientist to select, combine, or revise the directions, and record their choice and reasoning in the plan's Research and directions considered section. Provide a recommendation if requested. If choosing requires data exploration, agree on an initial investigation that can inform that choice.

### 5. Complete and review the plan

Check Research and directions considered in `analysis_plan.md` for the data scientist's agreed direction. If no choice has been recorded, ask for it before completing the plan for a direction. Keep options and any draft approach marked as pending selection until that decision is made.

Use the [analysis-planner](skills/analysis-planner/SKILL.md) skill to complete `analysis_plan.md` for the agreed direction, including its scope, next steps, and unresolved questions. Follow the skill’s review procedure to check the plan against `problem_brief.md` and applicable analytical standards. Record the review findings and how they were addressed.

- Present the plan revision, review findings, unresolved questions, and proposed next step to the data scientist for approval. The data scientist obtains any required stakeholder decisions.
- Before marking the plan approved, check that they have explicitly approved this revision and its next step. Record the decision, person, date, revision, and conditions in Review and next step. If approval is missing, keep the plan marked as awaiting a decision.
- Stop after handing back the plan; do not begin data exploration automatically.

## Outputs, evidence, and learnings

Save the following files in the agreed run folder:

- `problem_brief.md`: Record the current situation, intended outcome, sources, assumptions, decisions, and unanswered questions from the framing discussion.
- `analysis_plan.md`: Record the relevant research, approaches considered, agreed direction, scope, candidate data and metrics, unresolved questions, review findings, and the data scientist's approval decision.

Use the templates provided with the two skills. Keep supporting evidence and decisions in the relevant file so the data scientist can review how the proposed investigation follows from the framing discussion.

The workflow is complete when the data scientist approves the current plan revision and its proposed next step. Record any conditions attached to that approval. Questions about data availability or suitability can remain open if the approved next step is intended to investigate them.

If work pauses before planning begins, save the current `problem_brief.md` and record the information or decision needed to continue. If planning has begun and approval is pending, also save `analysis_plan.md` as a draft. If the data scientist decides to pause or stop, record the reason and current status in the files created so far.

If the discussion identifies information that could help future requests, propose the specific addition to the shared context or playbook for the data scientist to review. Keep decisions that apply only to this request in its brief and plan, and do not change shared files without approval.
