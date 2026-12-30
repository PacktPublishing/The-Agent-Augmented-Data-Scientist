# Chapter 4: The Data Investigation and Exploration Playbook

## Purpose

Work with your agent to assess whether the available records support your analysis plan. Use the evidence to decide which questions to explore, when to revisit the plan with your stakeholders, and when to stop.

## Before you start

Open the repository in a coding agent that can run queries or code and save the results. Keep the shared resources you prepared in [Chapter 2](../chapter_02/README.md), the reviewed analysis plan from [Chapter 3](../chapter_03/README.md), and the relevant data available to your agent. To follow the Cascade Goods example, use Product Marketing’s channel-purchasing plan below. The supplied [purchase metrics](../../cascade_goods/execution/metrics/run_purchase_metrics.py) use Python 3 and its built-in SQLite support.

## Materials

| Resource | Use it to |
|---|---|
| [Channel-purchasing analysis plan](../chapter_03/examples/channel_purchasing_behavior/analysis_plan.md) | Review the proposed customer groups, observation periods, and decisions reserved for the first review. |
| [Cascade Goods data](../../cascade_goods/data/README.md) and [data dictionary](../../cascade_goods/data/data_dictionary.csv) | Check what each record represents, how the tables connect, and which dates the records cover. |
| [Metric registry](../../cascade_goods/context/metric_registry.md) | Check customer eligibility, completed purchases, and how discounts, refunds, and product costs enter the calculations. |
| [Data Investigation and Exploration Playbook](data-investigation-and-exploration-playbook/README.md) | Find the setup instructions, starting prompt, and both skills. |
| [Investigation log](data-investigation-and-exploration-playbook/skills/data-investigation/assets/investigation_log.md) and [exploration findings](data-investigation-and-exploration-playbook/skills/data-exploration/assets/exploration_findings.md) | See how to record checks, decisions, and evidence across rounds. |
| [Report template](data-investigation-and-exploration-playbook/skills/data-investigation/assets/report.html) and [report builder](data-investigation-and-exploration-playbook/skills/data-investigation/scripts/build_report.py) | Bring the investigation and exploration results together in one HTML report. |

## Work through the chapter

1. **Check the proposed comparison.** Identify customers whose first recorded completed purchase was in a store and who had 364 days of follow-up. Of the 18 who made no digital purchase during that window, only five bought in-store more than once. Why does that distinction matter for the planned comparison?
2. **Revisit the question.** In the chapter’s hypothetical discussion, Product Marketing shifts its focus to merchandise margin per order on Web and App. How would you revise the plan to account for customers who placed orders through both channels?
3. **Decide when to stop.** Web orders averaged USD 10.39 more merchandise margin than App orders. Review the uncertainty interval, the checks on refunds, and the quarterly comparisons. What would you tell Product Marketing about whether to favor either channel?

## Chapter assignment

Choose one metric or comparison from your own plan, or use the Cascade Goods data. Adapt the playbook’s [instructions](data-investigation-and-exploration-playbook/instructions.md) and [rules](data-investigation-and-exploration-playbook/rules.md) to specify which decisions need your review.

Use [`data-investigation`](data-investigation-and-exploration-playbook/skills/data-investigation/SKILL.md) to check the relevant fields, coverage, and joins. Verify one consequential result with a trusted query using the same definition and scope, or calculate it from a small set of records. Decide whether to proceed, narrow the question, or pause. If you proceed, use [`data-exploration`](data-investigation-and-exploration-playbook/skills/data-exploration/SKILL.md) to examine the agreed question and review which explanations remain open.

## What you should have

Keep your updated analysis plan, investigation log, and supporting calculations together with any exploration findings and the report. Include a short handoff explaining what you verified, what you decided, what remains unresolved, and where to resume. In [Chapter 5](../chapter_05/README.md), you’ll use this evidence to select a question for statistical analysis.

Return to the [repository guide](../../README.md) for other chapters and reusable materials.
