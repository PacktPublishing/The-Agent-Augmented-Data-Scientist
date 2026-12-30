---
name: data-investigation
description: Check whether source data supports a reviewed analytical question. Use before exploration or when a new snapshot, definition, or join could change an existing analysis. Record evidence and unresolved decisions in investigation_log.md.
---

# Data investigation

Establish what the available records can support and bring consequential limitations to the data scientist. Use [data-exploration](../data-exploration/SKILL.md) for the analytical comparisons that follow.

Read the playbook’s [instructions](../../instructions.md) and [rules](../../rules.md).

## 1. Read the handoff

Read the reviewed plan or agreed request, its next step, and relevant shared context. Identify the question, intended use, population, measures, source versions, and review point.

Before running anything, [plan the round](../../instructions.md#plan-each-round): the question, the checks and views, a recommended depth, and any input you need. Wait for the data scientist's go-ahead and depth choice.

After the go-ahead, check the premise first. Confirm with a quick count that the population, events, or comparison the question is about exist in enough numbers for the planned comparison. Treat the count as provisional until keys, joins, and eligibility are checked. If it looks too small, report it early with the counts and the options it leaves.

Create or update `investigation_log.md` in the agreed run folder using [the template](assets/investigation_log.md), and `report.html` using [the report template](assets/report.html). Carry forward existing decisions and name any missing input that prevents a required check. For familiar data, refresh checks affected by the change and explain which earlier evidence still applies.

## 2. Understand how the records were produced

Establish each table’s grain, keys, date coverage, and update behavior. Inspect a few records against the dictionary. Distinguish identifiers from quantities and check relationships the analysis relies on.

Determine whether values come from system events, manual entry, derived fields, or a snapshot. Investigate relevant conventions such as future-date sentinels, status changes, delayed events, and renamed categories. Compare documented meanings with observed values. When they disagree, reproduce a concrete example and identify the source owner or documentation needed to resolve it. Record the question under *Questions for source owners* in the log, with what the answer would unblock.

## 3. Assess coverage and field quality

Profile the fields needed for the question. Check types, formats, ranges, missingness, unexpected codes, duplicates, and numeric distributions.

Break consequential gaps down by relevant groups and periods. Ask whether missing records or fields could systematically exclude the customers or events the question concerns. Check freshness and partial periods against source documentation and update behavior. An observed maximum date alone cannot establish completeness.

For historical comparisons, check whether customers had comparable observation time and seasonal exposure.

Look at the data, not only for faults. For each population, measure, and comparison the plan names, choose the view that lets the data scientist judge whether it is workable, such as its size, distribution, or trend over time. When the data shows something unexpected, follow it and show what you found, even when it is not a problem. Choose views from the plan and the data rather than a fixed list.

Explain how each material issue affects a planned measure or comparison. Seek a source correction where feasible. Use the purpose and missingness pattern, not a fixed missing-value percentage, to guide any exclusion or imputation.

## 4. Verify joins and planned calculations

State the expected join relationship and resulting grain. Check keys on both sides, then compare rows, distinct IDs, unmatched records, and relevant totals before and after the join. Look for multiplication, dropped records, and filters on joined fields. Report match rate separately from completeness of the added fields.

Trace consequential calculations to the unit counted, numerator, denominator, dates, and exclusions. Reconcile against a trusted calculation on the same basis or reconstruct a small case from underlying records. State what the comparison verifies.

For each planned measure, record what we can calculate, what it describes, and whether that is enough for the intended use. If it is a proxy, name the behavior actually observed. Preserve unresolved definitions and proposed metrics with their actual status.

## 5. Review readiness and hand off

For each required check, link the calculation and result in the log.

Add each group of checks to `report.html` as you finish it ([report](../../instructions.md#outputs-and-evidence)). Include the views that show the data is fine, not only those behind problems. [Check each result](../../instructions.md#outputs-and-evidence) before reporting it.

Report back in chat in the [agreed format](../../instructions.md#outputs-and-evidence), covering:

- **Checks:** one line per check, flagged.
- **Problems that matter:** two or three at most, each with one number and what it affects.
- **Views:** show the one or two charts that matter most. The rest are in the report.

For a consequential issue, the log records the affected counts, practical options, and what each would allow us to conclude.

Pause where the plan requires review.
