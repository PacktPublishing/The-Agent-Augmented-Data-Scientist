# Data Investigation and Exploration Playbook

Use this playbook with a coding agent to assess whether data supports an analytical question and explore it with the data scientist. The agent shares a short plan before each round and waits for the go-ahead.

| Stage | Skill | Output |
|---|---|---|
| Understand sources, verify joins and measures, assess coverage | [data-investigation](skills/data-investigation/SKILL.md) | `investigation_log.md`, `report.html`, supporting checks, and readiness decisions |
| Explore questions, distinguish explanations, check robustness | [data-exploration](skills/data-exploration/SKILL.md) | `exploration_findings.md`, sections in `report.html`, evidence, and next decisions |

[Instructions](instructions.md) define the workflow and handoffs. [Rules](rules.md) define evidence requirements and decision boundaries. Both skills link to their output templates, including a shared HTML report template.

## Start a run

Open a coding agent in a workspace with access to the plan, shared context, source files, and an agreed output folder. The agent needs to execute queries or code and save supporting files. Load the skills through your harness, or explicitly supply `instructions.md`, `rules.md`, and the relevant `SKILL.md` with its linked files. Keep templates and inputs intact.

Use the [Chapter 3 channel-purchasing plan](../../chapter_03/examples/channel_purchasing_behavior/analysis_plan.md) and the [Cascade Goods context and data](../../../cascade_goods/). The first round runs readiness checks E1–E10 with descriptive views of the planned populations and measures, then presents decisions at RP1. E8 includes feasibility counts for proposed groups. Exploration can follow at any time once you agree its plan and depth. Choices fixed at RP1 and RP2, checks E11–E13, and clustering wait for those reviews. Product Marketing approval is required before proposed value results can be shared as an agreed measure.

> Follow the Data Investigation and Exploration Playbook. Read the reviewed channel-purchasing plan and use the data-investigation skill to check E1–E10 on the Cascade Goods snapshot. Share your plan and a recommended depth before running anything. Show me what the data looks like for the planned populations and measures. Save investigation_log.md, report.html, and supporting evidence in the run folder. Stop at RP1 and present the decisions I need to make.

For an exploration round, ask `data-exploration` to propose a plan for the questions you want to pursue, including any RP1 decisions you have made, and agree it before the agent runs it. Reuse the readiness evidence that still applies.

To compare runs as the playbook changes, review each one against the [run checklist](run_checklist.md).

When sharing a demonstration, record the actual run date, harness and model where available, instruction-loading method, relevant dependencies, source revisions, and commands. Preserve the actual outputs and exchanges used for screenshots.
