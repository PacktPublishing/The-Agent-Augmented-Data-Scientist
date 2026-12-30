---
name: statistical-planning
description: Turn an analytical question into an agreed statistical plan covering what to estimate, what can be claimed, the method, the checks, and when to stop. Use after investigation and exploration, or when a question needs an estimate, comparison, or relationship. Record the plan in statistical_plan.md and stop for approval.
---

# Statistical planning

Follow the [instructions](../../instructions.md) and [rules](../../rules.md). Record the plan with [the template](assets/statistical_plan.md).

## 1. Start from what is known

- Read the earlier plan, findings, and decisions before asking the data scientist to repeat them.
- Sort what the analysis relies on into established (with links), assumed, and unresolved (with who can answer).
- If an assumption could change the answer, explain how, say what can still be answered, and ask for a decision.
- If no exploration covers the question, propose a few readiness checks first, such as keys, coverage, and missing values. Do not calculate the result yet.

## 2. Define the question

- Name the decision the answer will inform.
- Define the quantity: population, period, measure, scale, and any groups and direction.
- State what one row represents, how rows are weighted, and what the uncertainty should generalize to.
- If another population, period, or measure is also reasonable, say how the answer would differ and let the data scientist choose before you write the plan.
- Agree what result would change the decision. For a difference, this is the range too small to matter.
- State whether the claim is descriptive, associative, or causal.
- If the decision needs a causal answer the design cannot give, say so now and offer the narrower claim.

## 3. Challenge the design

- Check that the denominator matches the question. Separate a known zero from a missing observation.
- List what could weaken the working hypothesis, including other explanations for the same result. Link each to a check or a limitation.
- Check whether the data can give the precision the decision needs, without looking at the result itself.
- If comparing groups, check that group definitions, timing, and observation periods support the comparison. A field showing current status may not reflect the period analyzed.
- If adjusting for other variables, give the reason for each, when it was measured, and whether it would remove records.

## 4. Recommend an approach

- Choose the simplest method that answers the question. Start from the [method guide](references/method_guide.md).
- Explain why it fits, what it assumes, and what would make it fail.
- Raise an alternative when it could change the answer or its reliability.
- List comparisons already seen during exploration and how repeated testing will be handled.

## 5. Plan the checks and get approval

- Plan how to confirm that the right records reach the method, and how to verify the main estimate independently.
- Test the assumptions most likely to change the conclusion, and say what result would prompt a change.
- Say when to stop.
- Summarize the approach, the limits on the claim, and the open decisions in chat.
- Record the approval and its conditions, then hand off to [statistical-analysis](../statistical-analysis/SKILL.md).
