---
name: data-investigation-and-exploration-rules
description: Conditions for using analytical evidence, changing scope, and handing investigation decisions back to the data scientist.
owner: "Author review pending"
status: draft
---

# Data Investigation and Exploration Playbook rules

## 1. Preserve the agreed definitions and scope

- Apply the reviewed population, grain, dates, filters, and metric definitions. State consequential exclusions in the review summary. When sources conflict or a definition may be unsuitable, show what is affected and pause dependent work. Continue independent checks within scope.
- Treat incomplete observation as a coverage issue. Distinguish a missing period from a fully observed period with no activity.
- Exploring the data is always allowed once the data scientist agrees the round's plan and depth ([Plan each round](instructions.md#plan-each-round)). When the data scientist asks a question, answer it and propose next steps rather than acting on them.
- Review points gate conclusions and commitments, not looking at the data. Label exploratory views descriptive. Choices that set the population, groups, windows, or metrics, model fitting, and sharing results beyond the data scientist wait for the review the plan requires.

## 2. Preserve the meaning of the evidence

- Investigate unusual values and missingness before proposing treatment. Explain how any exclusion, imputation, or correction changes coverage and interpretation. Preserve source records and record transformations.
- Keep sensitivity checks labeled with their alternative assumptions and populations. A sensitivity check does not replace the agreed primary definition.
- Distinguish a descriptive pattern, a plausible explanation, and a causal conclusion. Account for small groups, repeated observations, and the number of comparisons when assessing evidence. Avoid declaring an exploratory finding confirmed solely because it appeared in several related cuts.

## 3. Make findings traceable

- For consequential findings, record the source version, calculation or query, grain, filters, and denominator. Label hypotheses and unresolved limitations separately from observed results.
- Follow the shared data-handling requirements. Keep row-level evidence in the authorized workspace and use only aggregates in the handoff.

## 4. Bring decisions back for review

The data scientist decides changes to scope, population, windows, metrics, and proposed use. Present the issue, the affected evidence, and the practical options. Record the decision, person, date, scope, and any conditions. While a decision is pending, label it as pending. When new evidence changes the basis for an earlier decision, retain the earlier record and bring the affected decision back for review.
