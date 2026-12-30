---
name: analytical-problem-framing-rules
description: Conditions for using evidence, making assumptions, and approving an analytical framing and plan.
owner: "Author review pending"
status: draft
last_reviewed: "2026-10-21"
---

# Analytical Problem Framing Playbook rules

## Applicable rules

Follow these rules when carrying out [instructions.md](instructions.md). The data scientist running the playbook reviews the brief, research, proposed directions, and final plan. They obtain any required decisions from stakeholders or owners of shared definitions and policies.

### 1. Record sources, assumptions, and unanswered questions

- In `problem_brief.md` and `analysis_plan.md`, link each claim that affects the proposed investigation to its supporting source. Record the source path or URL, the information it supports, and its date or version when available.
- For information supplied during the conversation, record who supplied it. For decisions, also record the date and what the person agreed.
- Label explanations that have not been checked as possible explanations or assumptions. A person's concern alone does not establish its cause. Keep this distinction even if the data scientist approves using an assumption for planning.
- Record unanswered questions and conflicting evidence, including which decision or work they affect. Ask the data scientist whether to resolve each gap before proceeding or carry it forward with a stated assumption or follow-up check.

### 2. Obtain approval at the required checkpoints

Record only answers and approvals the data scientist has supplied. Keep proposed choices marked as pending until confirmed.

#### Before planning begins

- Ask the data scientist to review the information, supporting sources, assumptions, and unanswered questions in `problem_brief.md`. They must confirm what can be used for planning and explicitly approve the current brief revision.
- Record their decision, the revision, and any conditions in Handoff review. Begin work with `analysis-planner` only after that approval.
- If approval is missing or a required condition remains unresolved, pause planning. Ask the data scientist to resolve it or explicitly approve proceeding with the gap recorded.

#### Before using research to shape the directions

- Present the relevant findings, sources, and proposed use to the data scientist for review. Review related findings together and record which they approve in Research and directions considered in `analysis_plan.md`.
- Explain what each external source establishes and what remains uncertain about applying it here. An example from another organization does not establish facts about this team's situation.
- Keep unreviewed findings marked as pending. Wait for confirmation before using them to shape the proposed directions.

#### Before completing the plan for a direction

- Ask the data scientist to select, combine, or revise the proposed approaches. Record their choice and reason in Research and directions considered in `analysis_plan.md`.
- Options and draft approaches may be recorded before selection, but must remain marked as pending. Complete the plan for a direction only after the data scientist confirms it.
- If choosing between approaches requires data exploration, the data scientist may approve an initial investigation to inform that choice.

#### Before marking the plan approved

- Present the current `analysis_plan.md`, review findings, unresolved questions, and proposed next step to the data scientist. Obtain explicit approval for that revision and next step.
- Record the decision, person, date, revision, and conditions in Review and next step. Until approval is given, keep the plan marked as awaiting a decision. An agent's review or an earlier direction choice cannot substitute for this approval.
- Approval covers the stated plan and next step. Obtain separate authorization before contacting people, changing shared files, or beginning downstream execution.

#### When an approved decision changes

- If new information changes the intended outcome, scope, metric meaning, or approach, identify the affected approval and mark it as needing review. Preserve the previous decision and explain what changed.
- If the current situation or intended outcome changes, update `problem_brief.md` and obtain approval for the revised brief before continuing planning from it. Update the brief revision referenced in `analysis_plan.md`.
- Pause work that depends on the changed decision until the data scientist confirms how to proceed. Obtain approval for the revised plan before marking it approved.

### 3. Use agreed metric definitions and review new ones

- Use the applicable definitions in the shared metric registry and link them from the brief or plan. If a definition conflicts with the request, follow Exceptions and conflicts below before using it.
- For a new metric, discuss what it measures, how it would be calculated, and why it is needed with the data scientist. Keep it marked as proposed until they agree on its use.
- Ask the data scientist whether the metric applies only to this analysis, belongs in reusable playbook guidance, or should be proposed for the shared registry. Record that decision. Changes to shared definitions require their owner's approval.
- For a proposed target or quality threshold, record why it was chosen and who approved it. Record whether it measures the intended outcome or a requirement the analytical output must meet before use.
- Leave unknown baselines, targets, and measurement periods unresolved. Record what is needed to establish them and who will decide. Data exploration will check whether the available data can support the proposed measures.

### 4. Leave data exploration for the next workflow

Use the available documentation and previous analyses to identify possible data sources. Record what still needs to be checked, such as coverage, missing values, or whether sources can be joined. Data exploration will happen in the next workflow, where those checks can confirm whether the data supports the proposed analysis.

Do not run new data profiling, joins, calculations, models, or experiments during this playbook, or describe those checks as completed. If the data scientist asks to begin investigating the data, explain that this starts a different workflow and hand back the current plan.

### 5. Follow shared access and data-handling requirements

- Follow the access and data-handling requirements in the shared team context and `DS_STANDARDS.md` identified during setup. If permission to use a source is unclear, ask the data scientist before accessing it.
- Record unavailable sources and which questions they leave unanswered. Continue only with information you are permitted to access.
- Keep private request details out of public search queries. Use a general description of the analytical problem.

## Exceptions and conflicts

- Show conflicting instructions, rules, or definitions to the data scientist. Explain which decision or work is affected and pause that work. Work that does not depend on resolving the conflict may continue.
- Resume the paused work only after the data scientist communicates the resolution and any required owner approval is recorded in the brief or plan.
- Record an authorized exception with its reason, approver, scope, and duration where relevant. Apply it only within those limits.
- Bring proposed changes to shared context, definitions, or policies to the data scientist for the relevant owner's review. Keep run-specific exceptions with the analysis; they do not change shared files or grant additional access.

