# Chapter 3: The Analytical Problem Framing Playbook

## Purpose

Work with your agent to clarify a stakeholder's request, compare possible analytical directions, and agree on what to investigate first. You'll use a problem brief to capture what the stakeholder wants to achieve and an analysis plan to record how you intend to approach the problem.

## Before you start

Open a local copy of this repository in a coding agent that can read the project files and save your brief and plan. For the worked examples, use the [Cascade Goods shared context](../../cascade_goods/context/). For your own request, use the shared resources you prepared in [Chapter 2](../chapter_02/README.md).

## Materials

| Resource | Use it to |
|---|---|
| [Playbook template guide](templates/playbook_template_guide.md), [`instructions.md`](templates/instructions.md), and [`rules.md`](templates/rules.md) | Write the steps and review requirements for a recurring workflow. |
| [Analytical Problem Framing Playbook](analytical-problem-framing-playbook/README.md) | Start a run and find the two skills and their output templates. |
| [Completed Cascade Goods examples](examples/README.md) | Compare the two requests, their approved briefs, and the decisions recorded in each plan. |
| [Analytical Reviewer](../../cascade_goods/execution/agents/analytical_reviewer.md) | See [how to request a separate review](../../cascade_goods/execution/agents/README.md) of your draft plan before approving it. |

## Work through the chapter

1. **Write an instruction and a rule.** Revisit the segmentation request from Chapter 2. What should the agent ask if the campaign objective is missing? Describe that step in the instructions. In the rules, specify which decisions must wait for the campaign owner's answer.
2. **Follow the channel-purchasing request.** See how clarifying what Product Marketing meant by “channel” shaped the [problem brief](examples/channel_purchasing_behavior/problem_brief.md). In the [analysis plan](examples/channel_purchasing_behavior/analysis_plan.md), look for the reviewer's concern about seasonality. How soon would a customer who first purchased in October encounter the holiday season compared with someone who started in January?
3. **Examine the promotions request.** Identify the missing promotion records in the [problem brief](examples/promotion_effectiveness/problem_brief.md). Check the [analysis plan](examples/promotion_effectiveness/analysis_plan.md) for the conditions under which a transaction-only analysis would add something to Product's existing reports.

## Chapter assignment

Choose an ongoing request you're authorized to share with your agent. You can use the workflow in your [Chapter 1 opportunity brief](../chapter_01/README.md).

Create or adapt [`instructions.md`](analytical-problem-framing-playbook/instructions.md) and [`rules.md`](analytical-problem-framing-playbook/rules.md) for your business context. Specify which shared resources the agent should use and which decisions require your review.

Use [`problem-grilling`](analytical-problem-framing-playbook/skills/problem-grilling/SKILL.md) to clarify the request and review the problem brief. Once you approve it, use [`analysis-planner`](analytical-problem-framing-playbook/skills/analysis-planner/SKILL.md) to research the question, compare approaches, and develop a plan for the direction you choose.

Ask the Analytical Reviewer to examine the draft. Discuss its suggestions with your agent and record the changes you agree on. Before approving the plan, decide which questions you can investigate now and which require a follow-up with the stakeholder.

## What you should have

- A reviewed `problem_brief.md` that explains the request, its intended use, and what still needs clarification.
- An approved `analysis_plan.md` that identifies the first investigation, the assumptions to check, and the questions to take back to stakeholders.

Keep both files for the data investigation and exploration work in [Chapter 4](../chapter_04/README.md).

Return to the [repository guide](../../README.md) for other chapters and reusable materials.
