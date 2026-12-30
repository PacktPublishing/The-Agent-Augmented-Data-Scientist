---
name: "[playbook-name]-rules"
description: >
  [Task-specific constraints and decision boundaries for this playbook.]
owner: "[Name, role]"
status: draft
last_reviewed: "[YYYY-MM-DD]"
---

# [Playbook name] — rules

Replace the guidance below with reusable constraints specific to this playbook. Reference shared definitions and standards instead of copying them. Keep workflow steps and checks beside the relevant actions in [instructions.md](instructions.md).

## Applicable rules

Include only rules needed for this class of work. These may cover:

- Local definitions, populations, observation windows, and exclusions.
- Method constraints, interpretation limits, and decision thresholds.
- Conditions the agent can handle within its assignment and those requiring human judgment.
- Boundaries on changing data, sharing outputs, or taking action.

Write each rule in short, direct sentences. Keep its conditions, required action, and exceptions together. For each rule, specify:

- When it applies and what the agent must do.
- What happens if the requirement is unmet or information is missing, which work must pause, and what permits it to resume.
- Why the rule exists, with a link to its authoritative source or supporting evidence.
- Who owns the rule or approves a decision when this differs from the file owner. If approval is required, state what must be approved, where to record the decision, and what changes require renewed approval.
- Its period of applicability when it depends on a dated policy or temporary condition.

For thresholds, record the rationale, supporting evidence, approval, and decision they control. For exclusions, name the affected population, filter, rationale, and expected impact where known; do not leave material population changes hidden in code.

Do not invent thresholds to fill this template. Where the task requires a choice that is not yet agreed, state who resolves it and when. Keep choices specific to one run in the run's record unless reviewed for wider reuse.

## Exceptions and conflicts

Identify the person running the playbook who receives conflicts and coordinates a decision, usually the data scientist. Specify any other owner's approval needed for shared definitions or policies.

Instruct the agent to show that person the conflicting guidance, explain the affected decision or work, and pause that work. Work that does not depend on resolving the conflict may continue. State where to record the resolution and required approvals before the paused work resumes.

Record any authorized exception, its reason, who authorized it, and its scope or duration. A local exception does not change a shared definition. Propose durable changes to the relevant owner for review.
