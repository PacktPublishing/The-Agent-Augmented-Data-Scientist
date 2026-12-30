# Chapter 5: The Statistical Analysis Playbook

## Purpose

Work with your agent to choose a statistical approach, check how it was applied, and decide what you can tell a stakeholder. In the Cascade Goods example, you'll examine whether loyalty members generate more annual merchandise margin per customer than nonmembers and how useful that comparison is for planning outreach.

## Before you start

Open the repository in a coding agent that can read and write files and run Python. Bring the latest version of your analysis plan and the findings from [Chapter 4](../chapter_04/README.md). You can also start with a question you've already explored or follow the Cascade Goods example below.

From the repository root, activate the Python environment your agent will use. We tested the following package versions with Python 3.11. If you already have the packages installed, skip the first command.

```sh
python3 -m pip install numpy==1.26.4 pandas==2.2.2 scipy==1.13.1 statsmodels==0.14.2
python3 chapters/chapter_05/statistical-analysis-playbook/skills/statistical-analysis/scripts/test_stats_helpers.py
```

Look for `PASS test_reconciliation_finds_units_an_inner_join_dropped`. How can every row pass its checks while three eligible customers are missing from the table?

## Materials

| Resource | Use it to |
|---|---|
| [Statistical Analysis Playbook](statistical-analysis-playbook/README.md) | Find the starting prompt and instructions for running the playbook. |
| [Cascade Goods data](../../cascade_goods/data/README.md), [business context](../../cascade_goods/context/business_context.md), and [metric registry](../../cascade_goods/context/metric_registry.md) | Check how loyalty membership is recorded, which accounts qualify, and how to calculate merchandise margin. |
| [Statistical planning skill](statistical-analysis-playbook/skills/statistical-planning/SKILL.md) and [method guide](statistical-analysis-playbook/skills/statistical-planning/references/method_guide.md) | Review what each proposed method estimates and which assumptions to examine. |
| [Statistical analysis skill](statistical-analysis-playbook/skills/statistical-analysis/SKILL.md) and [shared checks](../../cascade_goods/execution/checks/README.md) | Trace the observations in the comparison back to the source records. |
| [Python functions](statistical-analysis-playbook/skills/statistical-analysis/scripts/stats_helpers.py) and [tests](statistical-analysis-playbook/skills/statistical-analysis/scripts/test_stats_helpers.py) | Inspect the calculations and the examples used to verify them. |
| [Run checklist](statistical-analysis-playbook/run_checklist.md) and [Analytical Reviewer](../../cascade_goods/execution/agents/analytical_reviewer.md) | Evaluate the agent's decisions and check the conclusions in the report. |

## Work through the chapter

In Chapter 4, the evidence didn't support favoring Web or App on merchandise margin per order. Product Marketing now wants to compare customers across all channels. If you're starting here, share that earlier finding with your agent along with the Cascade Goods context and data. Use the [loyalty request](statistical-analysis-playbook/README.md#start-a-run) and review your agent's proposal before sharing the decisions made in the book.

1. **Choose the observation period.** Product Marketing evaluates customer value annually. Would a customer who opened an account in March 2024 qualify for a comparison covering both 2024 and 2025? What changes if you use 2025 alone?
2. **Check who counts.** The chapter includes eligible customers who opened accounts before January 1, 2025. Check how your agent handles customers who made no completed purchases in 2025. How would starting from the orders table change the question?
3. **Examine the difference.** In the chapter, customers recorded as members generated USD 161.87 more in merchandise margin on average than nonmembers in 2025 (95% confidence interval from USD 93.08 to USD 230.66). How much do the ten highest-margin members influence that estimate? Keep the original comparison alongside this check.
4. **Review the outreach recommendation.** Most customers in the top fifth by merchandise margin were nonmembers. What proportion of each group reached the top fifth? Explain why these two ways of counting lead to different interpretations.
5. **Review the follow-up.** Check whether the agent kept the same customers when it adjusted the comparison for account tenure and region. The records show when customers opened their accounts. What does the comparison tell you about past purchases, and what would you need to establish whether joining the program changed purchasing behavior?

## Chapter assignment

Choose one question from your own work or the Cascade Goods example. Explain what decision the findings could inform. Use `statistical-planning` to review the proposed method, the population and measure it applies to, and one assumption that could change your conclusion. Decide how to check it before approving the plan.

Use `statistical-analysis` to carry out the agreed work. Independently verify one calculation and trace the planned check to the evidence in the findings. Record why you kept the approach, revised it, or stopped. Write a short answer to the original question that explains the uncertainty, practical implications, and limitations. If you stopped, explain what you would need to proceed.

Complete the run checklist yourself or ask a separate reviewer to assess the work. If you used a reviewer, record which recommendations you accepted and why. Identify where the agent performed well and where you had to intervene. Propose one change to the playbook and explain how it would improve the next run.

## What you should have

- Completed copies of the [statistical plan](statistical-analysis-playbook/skills/statistical-planning/assets/statistical_plan.md) and [findings](statistical-analysis-playbook/skills/statistical-analysis/assets/statistical_findings.md) templates that show how the checks influenced your decisions.
- Your report, supporting calculations, completed checklist, and one improvement for the next run.

Return to the [repository guide](../../README.md) for other chapters and reusable materials.
