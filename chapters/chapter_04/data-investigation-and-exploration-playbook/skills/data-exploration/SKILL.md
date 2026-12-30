---
name: data-exploration
description: Investigate analytical questions through purposeful EDA, competing explanations, and sensitivity checks. Use whenever the data scientist wants to explore the data, after sharing a short exploration plan and getting their go-ahead. Record findings and next decisions in exploration_findings.md and the run's report.html.
---

# Data exploration

Use the available data to investigate the agreed question, evaluate plausible explanations, and recommend the next useful step, at the depth the data scientist chooses.

Read the playbook’s [instructions](../../instructions.md) and [rules](../../rules.md), the current plan, and relevant findings from [data-investigation](../data-investigation/SKILL.md).

## 1. Establish the current round

Identify the questions, definitions, population, limitations, and review point.

Before running anything, [plan the round](../../instructions.md#plan-each-round): the question, the comparisons and views, a recommended depth, and any input you need. Resolve only missing choices that materially change the work, and wait for the data scientist's go-ahead and depth choice.

Create or update `exploration_findings.md` using [the template](assets/exploration_findings.md), and add an exploration section to the run's `report.html` ([report template](../data-investigation/assets/report.html)).

## 2. Establish a useful first view

Start with a baseline for the relevant population, then examine dimensions that could explain it. Consider group sizes, time, distributions, and relationships as the question requires.

| Question | Starting view | Check |
|---|---|---|
| Which groups are represented? | Counts and shares, bar chart | Denominator, blanks, sparse groups |
| How are numeric values distributed? | Histogram, quantiles, box plots across groups | Skew, extreme values, group sizes |
| What changed over time? | Line chart with supporting counts | Partial periods, seasonality, consistent definitions |
| How do variables relate? | Cross-tab for categories, scatterplot for numeric pairs | Group composition, sparse combinations, plausible confounders |

Use these starting views and the examples below as prompts for judgment. Look for other dimensions, relationships, or methods that could materially answer the agreed question. Pursue useful follow-ups within scope and explain why they matter. Propose extensions when they change the question or need the data scientist's agreement.

Consider other forms of exploration when the data and question call for them:

- **Cohorts and lifecycle.** Compare behavior by start period or time since an event, with comparable follow-up and explicit treatment of incomplete observation.
- **Funnels and sequences.** Examine transitions, drop-offs, repeat events, and elapsed time. Check event ordering and the population eligible for each step.
- **Concentration and interactions.** Assess whether a few entities drive a total or whether a relationship changes across combinations of relevant dimensions. Check group sizes before pursuing finer cuts.
- **Timing and geography.** Investigate lags, recurring cycles, or location differences using meaningful time intervals and comparable populations or exposure.
- **Text and categorical detail.** When comments, reasons, or codes matter, examine themes and representative examples. Check the source records behind any automated grouping.

Choose views that reveal something relevant. Label units, periods, populations, and sample sizes where needed. Summarize what it shows and the next check it suggests, [check the result](../../instructions.md#outputs-and-evidence), and add it to `report.html`.

## 3. Follow patterns and competing explanations

Steps 3 and 4 apply to a full analysis. In a quick look, check a surprise's counts and denominator and rule out obvious recording issues, then record it as a lead with the follow-up that could explain it, and go to step 5.

Reproduce a material surprise from the underlying records before interpreting it. Identify plausible explanations and choose a follow-up that can distinguish them.

- If a number differs from what the team has seen before, check that both use the same definition, period, and population. Then ask whether the business changed, the data changed, or we are counting differently.
- If a rate changes, inspect its numerator and denominator.
- If an average changes, examine the distribution, extreme values, and changes in group mix.
- If customer spend differs, check purchase frequency and spend per order.
- If a time trend breaks, check source changes, partial periods, and business events.
- If an overall relationship appears, inspect relevant groups and consider confounding or reverse direction.

Use the explanations relevant to the finding. Describe what each check supports, weakens, or leaves unresolved. Evidence consistent with an explanation can still leave alternatives open.

Return to `data-investigation` when a source issue undermines a comparison.

## 4. Check whether the interpretation holds

For findings that could guide a decision, identify the choices most likely to change the interpretation. Where useful and within scope, compare reasonable time aggregations, populations, observation windows, or treatments of unusual values.

Keep the population comparable when isolating a window or definition change. Report any population expansion separately. Show practical effect sizes and relevant uncertainty. For repeated customer records, account for dependence when estimating uncertainty.

Before attaching greater weight to a finding, consider whether another period, held-out records, or an appropriate confirmatory analysis could test it.

## 5. Choose the next step and review

Prioritize follow-ups by their relevance to the decision, ability to distinguish explanations, evidence available, and likely effort. Recommend the most useful next check with a reason. Stop when the agreed questions are adequately addressed, the next step needs unavailable evidence, the review point is reached, or further work is unlikely to change the decision.

Record avenues that yielded little and why they were set aside.

Report back in chat in the [agreed format](../../instructions.md#outputs-and-evidence), covering:

- **Findings:** two or three at most, each with one number and the chart or table that shows it. The rest are in the report.
- **Still unexplained:** the open explanations that could change the interpretation.
- **Next step:** the check you recommend and why.

Keep later rounds in the same findings record, updating conclusions when new evidence changes them.
