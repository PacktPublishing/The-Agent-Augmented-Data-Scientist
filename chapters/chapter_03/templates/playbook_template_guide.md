# Analytical playbook templates

Use these templates to define one class of analytical work, such as problem framing, data investigation, or a recurring segmentation task. Each playbook specifies the inputs, approach, outputs, verification, and human decision boundaries needed to carry out that work.

These are authoring templates. Replace the guidance and placeholders with concrete instructions for the task. Cascade Goods-specific versions will be developed with the individual playbooks.

## Instructions and rules

| File | Purpose | Example |
|---|---|---|
| [instructions.md](instructions.md) | How to carry out the work: inputs, context references, steps, capabilities, checks, outputs, and human checkpoints. | Check whether each cohort has a complete observation window before calculating retention. |
| [rules.md](rules.md) | Task-specific definitions, constraints, thresholds, and exception handling that govern the work. | Specify the observation window and agreed treatment of incomplete cohorts. |

Place a check beside the step it validates. Keep the full rule, its rationale, and its exception policy in `rules.md`. Use a brief reminder and reference at the affected workflow step so the agent knows when to apply it. Shared business context, data documentation, metrics, and analytical standards remain in their own files.

## Context, execution, and evidence

Chapter 1's three pillars run through both files:

| Pillar | How the templates support it |
|---|---|
| Context | Inputs and shared references in instructions; task-specific definitions and assumptions in rules. |
| Execution | Steps, skills, tools, code, subagents, and checkpoints in instructions; decision constraints and permitted actions in rules. |
| Evidence | Required artifacts, check results, review decisions, limitations, and learnings in instructions; criteria the evidence must satisfy in rules. |

The pillars describe what the playbook provides. They do not require three separate files or repeated sections in every document.

## Using the templates

1. Define the task and useful outcomes, including when the playbook applies.
2. Specify starting inputs and relevant shared references. State the required content and approvals, including for inputs supplied in an alternative format. Require an earlier playbook only when the workflow needs that dependency.
3. Write the steps, checks, and capabilities needed. Name specific skills and resources, state when to create or update artifacts, and define completion for each step. Leave room for the agent to adapt within the agreed boundaries.
4. Record task-specific constraints in rules.md and identify decisions requiring human input.
5. Define outputs and completion criteria, including required review decisions. Preserve evidence and useful learnings.

When a limitation affects the result, the agent explains its impact and available options. The data scientist decides how to proceed. Proposed changes to shared context or rules go through owner review before becoming defaults for future runs.

## Evaluating and maintaining a playbook

Keep playbook test cases, author review notes, and maintenance history with the authoring materials. The completed `instructions.md` should describe the checks and reviews needed during an analytical run.

Choose evaluation cases that exercise the playbook's decisions, including missing inputs, conflicting guidance, unmet approval conditions, and changes to earlier decisions where these apply. Define the expected behavior before running the cases and link the cases and results from the authoring notes.

Record the playbook version tested, relevant input and context versions, what was observed, and any behavior that remains untested. When updating the playbook, retain the reason for the change, reviewer decision, and supporting evaluation evidence.
