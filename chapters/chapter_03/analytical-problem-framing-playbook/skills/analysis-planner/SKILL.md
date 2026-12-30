---
name: analysis-planner
description: Research approaches, compare directions with the data scientist, and create analysis_plan.md from an approved problem_brief.md. Use after brief approval or when new evidence requires revising an existing plan.
---

# Analysis planner

Develop a plan for investigation from the approved `problem_brief.md`. Research relevant approaches, outline possibilities, and help the data scientist select a direction. Record research and options in a draft `analysis_plan.md`, then complete the plan for the agreed direction.

Read and follow the playbook's [instructions](../../instructions.md) and [rules](../../rules.md). Use the approved `problem_brief.md` and relevant shared context as inputs. Existing documents can inform the brief without repeating the interview, but planning requires approval of `problem_brief.md`.

## 1. Read the handoff

Check Handoff review in `problem_brief.md` for explicit approval of the current revision and any conditions. If approval is missing or a required condition remains unresolved, pause planning and ask the data scientist to resolve it or explicitly approve proceeding with the gap recorded.

Read the approved revision to identify the request, intended use, success criteria, and decisions already made. Preserve distinctions between evidence, human statements, assumptions, and proposals.

Prioritize the gaps that could affect your choice of investigation. If intent is too unclear to research usefully, return a focused question to the data scientist. If the gap concerns what the data will support, carry it into the proposed investigation. Do not restart settled questioning or quietly decide an unresolved stakeholder preference.

After confirming approval, create `analysis_plan.md` in the agreed run folder using [the plan template](assets/analysis_plan.md). If a plan already exists for this run, read and update it. Link the approved `problem_brief.md` revision and keep the plan in draft status while recording research, options, and pending decisions.

## 2. Research relevant approaches

Before searching, present the research questions and explain how each relates to the approved `problem_brief.md`. Identify any question that would extend the scope. Ask the data scientist to confirm or revise the questions. Begin research only after they explicitly confirm the questions to pursue, including any revisions. Record the agreed questions and their confirmation in Research and directions considered in `analysis_plan.md` before searching.

Start with relevant previous work and internal documentation where available. Use external primary sources when they can explain a method, feature, domain issue, or alternative interpretation. Research the agreed request before exploring additional questions. Adapt the depth to the problem; existing evidence may already be sufficient for a familiar request.

For material findings, retain the source, date or version where available, what it supports, and the limits of applying it here. Distinguish what the source says from your proposed adaptation. Where external examples disagree, explain the different conditions or the unresolved conflict. Record inaccessible sources without claiming to have reviewed them.

Use abstracts and summaries to identify relevant sources. Before using a specific numerical result or methodological claim to shape a direction, check it against the original source. Read the sections needed to understand the claim, its context, and its limitations. For each such claim, record the supporting section, page, or passage and any unresolved limitation alongside the finding in `analysis_plan.md`. If you cannot verify it, mark it as unverified and do not use it to justify a proposed direction.

Stop the research round when it supports a useful comparison of directions and the remaining gaps require human input or data investigation. Explain if further research could change a consequential choice. Keep the relevant findings and references in the draft `analysis_plan.md`; an additional research report is optional only when its size makes a separate reference useful.

Before using findings to shape the directions, present their sources, what they establish, and how they could apply to the request. Distinguish findings that support the agreed request from those that suggest additional work. Explain what that additional work would answer and ask whether it belongs in the plan. Ask the data scientist to confirm which findings to include. Review related findings together and record the decision in Research and directions considered in `analysis_plan.md`. Keep unreviewed findings marked as pending and wait for confirmation before using them to shape the directions.

If findings change the current situation or intended outcome, discuss the change with the data scientist. Use [problem-grilling](../problem-grilling/SKILL.md) when further questioning is needed. Update `problem_brief.md` and its revision, record what changed, and obtain approval in Handoff review before continuing planning from it. Update the brief revision referenced in `analysis_plan.md`.

## 3. Outline possible directions

Present a small set of materially different approaches appropriate to the request. Use one direction when the purpose and approach are already settled; avoid adding cosmetic alternatives. For each useful option, explain:

- The analytical question and what answering it would help decide or understand.
- The proposed type of investigation and any hypotheses worth exploring.
- Candidate data and metrics, including the information each source must supply.
- Assumptions, edge cases, constraints, and unresolved feasibility questions.
- What the approach could establish, what it would leave unanswered, and its likely effort or timing if there is a basis for estimating them.

Use the data dictionary to locate candidate sources and documented relationships. Separate that documentation from checks the next workflow must perform, such as coverage, identity linkage, or metric feasibility. Consider cases that could change the approach, such as populations with little history, without producing an exhaustive list of hypothetical failures.

Keep the proposed conclusion consistent with the method. Describing a difference does not establish its cause; a prediction does not establish an intervention's effect. For an exploratory question, identify possible explanations and evidence that would help distinguish them without forcing a fixed null hypothesis.

Present the directions and their trade-offs. If the data scientist asks for a recommendation, explain which direction you suggest, why it fits the intended outcome, and which assumptions or uncertainties could change that recommendation. Ask them to select, combine, or revise the options, or choose a bounded exploration to decide between them. Record the actual choice and reason. If they want a draft before choosing, mark the direction as pending selection and any recommendation as provisional.

## 4. Complete the plan for the agreed direction

Check Research and directions considered in `analysis_plan.md` for the data scientist's confirmed choice. If selection is pending, ask for the decision before completing the plan for a direction. Retain any draft options as pending selection.

Complete the existing `analysis_plan.md`, adapting its level of detail to the request. Capture the selected direction, reviewed research, alternatives, scope, success criteria, candidate sources, assumptions, and unanswered questions. Identify a useful first output, the proposed sequence, a review or stopping point, and dependencies on human decisions or data checks.

Carry important questions forward from `problem_brief.md` with their status and effect on the next step. Every material open item must be resolved with a reason, retained with a route to resolution, or explicitly excluded from the agreed scope. Link the approved `problem_brief.md` revision rather than reproducing the entire conversation.

Use confirmed timelines and responsibilities where available; mark estimates or unassigned items as such. Propose only the checks needed for this investigation and state what their evidence should establish. A template heading does not justify inventing a metric, target, hypothesis, or source.

## 5. Review and revise with the data scientist

Check the draft on two questions:

1. Does it reflect the intended use, outcome, scope, and decisions in the approved `problem_brief.md` and the data scientist's subsequent planning decisions?
2. Is the proposed analytical reasoning consistent with the evidence available, shared definitions, and analytical standards?

Record the issues found and how they were addressed in the plan. State what remains unchecked. If a separate reviewer is requested, supply the reviewed inputs and these questions, then bring unresolved findings back to the data scientist. A review should not execute the downstream analysis just to complete this plan.

Present the current revision, review findings, unresolved questions, and proposed next step to the data scientist for approval. Record their explicit decision, person, date, revision, and conditions in Review and next step. Until approval is given, save the plan as a draft awaiting the named decision. If the data scientist pauses or stops the work, record that status and the reason. Stop after the handoff; do not start the data investigation automatically.

When new evidence changes an approved decision, mark the affected approval as needing review and pause work that depends on it. Explain the change and preserve the previous decision. If context or intended outcomes change, follow the return to `problem-grilling` and brief approval described in Step 2. Revise the affected plan sections and obtain renewed approval before marking the revised plan approved.
