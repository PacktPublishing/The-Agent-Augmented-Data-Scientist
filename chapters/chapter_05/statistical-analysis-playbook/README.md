# Statistical Analysis Playbook

Use this playbook with a coding agent to choose a statistical approach for an explored question, run it with checks, and state what the evidence supports.

| Stage | Skill | Output |
|---|---|---|
| Define the question, agree what matters, choose the method and checks | [statistical-planning](skills/statistical-planning/SKILL.md) | `statistical_plan.md`, approved before analysis |
| Check the inputs, run the method, test the result, interpret it | [statistical-analysis](skills/statistical-analysis/SKILL.md) | `statistical_findings.md`, sections in `report.html`, code, and evidence |

| File | Contents |
|---|---|
| [instructions.md](instructions.md) | Workflow, approvals, and reporting |
| [rules.md](rules.md) | Safeguards that always apply |
| [method_guide.md](skills/statistical-planning/references/method_guide.md) | Methods, library settings, and how to read an interval |
| [run_checklist.md](run_checklist.md) | Checks for testing the playbook and guiding a review |

## Start a run

The agent needs:

- The agreed question or plan, earlier findings, shared context, and source files.
- An agreed output folder.
- Python with `pandas`, `scipy`, and `statsmodels`.
- The skills, loaded through your harness. Otherwise supply `instructions.md`, `rules.md`, and the relevant `SKILL.md` with its linked files.

The Cascade Goods example follows Chapter 4. The channel comparison did not support favoring Web or App on merchandise margin per order, so Product Marketing asks about loyalty members. Supply the Chapter 4 findings and the shared context.

> Follow the Statistical Analysis Playbook. Product Marketing wants to know whether loyalty members are more valuable customers than nonmembers, and by how much. Use the statistical-planning skill with the Chapter 4 findings to propose how we should answer this. Share your plan before running anything.

After approving the plan, ask `statistical-analysis` to run it. To test the playbook or compare runs, use the [checklist](run_checklist.md).

When sharing a demonstration, keep the actual outputs and exchanges, and record the date, harness, model, how the instructions were loaded, dependency versions, and source revisions.
