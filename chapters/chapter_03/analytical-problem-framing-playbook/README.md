# Analytical Problem Framing Playbook

Use this playbook to work with an agent on an analytical request or observation and develop a reviewed analysis plan.

## Workflow

| Step | Skill | Output |
|---|---|---|
| Understand the current context | `problem-grilling` | Current situation, sources, assumptions, and unanswered questions in `problem_brief.md`. |
| Understand the desired outcome | `problem-grilling` | Intended use, success criteria, constraints, and the data scientist's review of the brief. |
| Research the problem | `analysis-planner` | Relevant findings and sources in a draft `analysis_plan.md`. |
| Outline possible directions | `analysis-planner` | Approaches, trade-offs, and the data scientist's choice. |
| Complete and review the plan | `analysis-planner` | Investigation scope, next steps, unresolved questions, and approval status. |

The data scientist reviews the brief before planning begins, chooses the analytical direction, and approves the final plan and its next step. Data exploration follows in a separate workflow.

## Files

- [instructions.md](instructions.md) defines the workflow, handoffs, and human checkpoints.
- [rules.md](rules.md) defines the conditions the agent must follow.
- [problem-grilling](skills/problem-grilling/SKILL.md) guides the discussion of the request and provides the [problem brief template](skills/problem-grilling/assets/problem_brief.md).
- [analysis-planner](skills/analysis-planner/SKILL.md) guides research, approach selection, and planning, and provides the [analysis plan template](skills/analysis-planner/assets/analysis_plan.md).

## Start a run

Give your agent the request, any supporting material, and access to this playbook's files. Ask it to follow `instructions.md` and `rules.md`. Provide the locations of the shared context files and agree where to save this run's `problem_brief.md` and `analysis_plan.md`.

Keep the templates unchanged and save the completed artifacts in the agreed run folder.

## Completed examples

See the [Chapter 3 demonstrations](../examples/README.md) for the problem briefs and analysis plans from the channel-purchasing and promotion-effectiveness requests.
