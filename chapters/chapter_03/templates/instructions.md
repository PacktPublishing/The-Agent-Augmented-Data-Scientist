---
name: "[playbook-name]"
description: >
  [The analytical work this playbook performs and when to use it.]
owner: "[Name, role]"
status: draft
last_reviewed: "[YYYY-MM-DD]"
---

# [Playbook name]

Replace the guidance below with instructions for one class of analytical work. Keep the playbook concise; link detailed methods and resources where needed. Put reusable task-specific constraints in [rules.md](rules.md).

## Purpose and when to use

Describe the task or questions this playbook addresses, its intended users, and what a useful outcome looks like. State when it applies and any important limits on its scope.

## Inputs and context

List required inputs, their sources, expected grain or format where applicable, relevant parameters, and the steps that depend on them. Distinguish inputs needed to begin from information the workflow will discover or confirm. For missing, stale, or contradictory inputs, specify what the agent can retrieve, who resolves remaining gaps, and which steps must wait. Earlier analytical artifacts can supply inputs, but an equivalent brief or other suitable source can also provide them. State the content and approval requirements any alternative input must satisfy.

### Shared references

Replace the placeholders with applicable paths. Explain what each reference provides and when the agent should read it. Remove references the playbook does not use.

- Business context: [path]
- Team context: [path]
- Analytical standards: [path]
- Data documentation: [path]
- Metric registry: [path]
- Playbook-specific rules: [rules.md](rules.md). Instruct the agent to read and follow this file before beginning the workflow and check its conditions at the relevant steps.

Identify assumptions and known gotchas that require rechecking.

Keep values supplied for an individual run in that run's record rather than making them permanent rules.

## Workflow and decision boundaries

Write the analytical steps for this task. Identify necessary sequencing and checks while leaving room to investigate findings and choose an appropriate approach within the agreed boundaries.

Begin by establishing the immediate objective, proposed approach, checks, and needed human input, or use an existing plan where it still applies. Keep this proportional to the task and mark unresolved questions the workflow will address. For framing work, the final analytical question and plan emerge during the run. Obtain approval where required by the playbook or request.

For each substantive step, specify:

- The inputs and decisions required before the step can begin.
- The action to perform and the evidence or artifact it should produce. Name the files to create, read, or update, where they are saved, and what is handed to the next step. Explain how to handle files that already exist for the current run.
- The exact names and paths or links of relevant skills, tools, queries, scripts, or subagents. Explain what each provides and when to use it.
- Checks needed before relying on the result, what each check establishes, and what counts as an acceptable result. Link executable checks where available. Repeat affected checks after material changes to their inputs, definitions, code, or method.
- The condition that establishes the step is complete and permits the next step to begin.
- Conditions for changing approach, repeating a step, or pausing affected work, including what permits it to resume.

State which decisions the agent may make and which require human judgment. Keep each full rule in `rules.md`; place a brief reminder and reference beside the affected step.

At each human checkpoint, name the reviewer, what they must examine, and the decision required. Specify where to record the decision, person, date, artifact revision where applicable, and any conditions. State which work must wait and what allows it to resume. Explain which changes require renewed approval.

When a limitation blocks the intended result, explain its impact and available options so the data scientist can decide how to proceed.

## Outputs, evidence, and learnings

Name deliverables, audience, format, and storage location.

**Done when:** Specify the required outputs, checks, and review decisions that establish completion. Include valid outcomes such as an inconclusive result or a supported recommendation not to proceed.

Preserve material calculations, check results, assumptions, decisions, limitations, and newly discovered gotchas. Distinguish verified findings from unresolved concerns. Record useful learnings and propose updates to shared context or rules for owner review before they become defaults for future runs.

## Review

Specify any required specialist or human review and how findings are addressed. Review both analytical validity and whether the work addresses the agreed question within the recorded scope. Distinguish preparing an artifact from authorization to share it or act on it.
