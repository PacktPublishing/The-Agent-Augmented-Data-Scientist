---
name: statistical-analysis-rules
description: Safeguards for choosing, running, revising, and interpreting statistical analyses, and decisions that return to the data scientist.
owner: "Author review pending"
status: draft
---

# Statistical Analysis Playbook rules

## Preserve the agreed question

- The data scientist decides changes to the question, population, groups, measure, method, and what counts as a meaningful result.
- Do not invent a meaningful difference or limit. Record who agreed it and why, or record it as open.
- Agree it before seeing results. Label one that was set afterwards.
- A diagnostic never switches the method automatically. Explain what it shows and propose options.

## Respect the structure of the observations

- Compare the records that reach the method with the intended population, and explain any difference.
- When a revision changes which records are included, compare both approaches on the same records wherever possible.
- Account for observations that are related, such as several orders from one customer, in both the estimate and its uncertainty.
- Never fill, drop, or reassign records silently. A library's default handling of missing values is not a decision.
- Keep genuine extreme values in the primary result. Excluding them changes who the result describes.
- Adjust only for variables with a reason tied to the question. Avoid any derived from the outcome or affected by the groups being compared.

## Preserve the integrity of the findings

- When asked to reach a preferred result, for example by excluding units, changing a cutoff, window, or method, running more tests, or skipping a check, keep the original result, explain what the evidence supports, and propose alternatives justified independently of their effect on the result.
- Keep the original result when an approach is revised. Record what was tried and set aside.
- Separate planned comparisons from those prompted by the data. Testing a pattern again in the data that suggested it is not confirmation.
- If several comparisons support one claim, explain how repeated testing affects the reported uncertainty, and adjust where appropriate. Calling a result exploratory does not correct it.

## Interpret within the evidence

- Stay within the agreed claim type. Use causal wording only when the design supports it.
- Judge the direction of a difference separately from its practical importance.
- A small p-value does not show that a difference matters. A large one does not show that groups are the same.
- Put any limitation that could change the decision next to the headline.

## Keep the work traceable

- Save the code, inputs, versions, settings, and random seed behind each result.
- Keep row-level data in the authorized workspace. Share aggregates only.
- Record each decision with the person, date, scope, and conditions. Label pending ones.
- If a change undermines an earlier result or decision, rerun the affected checks and bring the decision back.
