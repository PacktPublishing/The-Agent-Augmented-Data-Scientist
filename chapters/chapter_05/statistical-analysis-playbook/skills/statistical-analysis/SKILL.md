---
name: statistical-analysis
description: Run an approved statistical plan, check the inputs and assumptions, test how well the result holds, and explain what it supports. Use after statistical_plan.md is approved. Record results and decisions in statistical_findings.md and the run's report.html.
---

# Statistical analysis

Follow the [instructions](../../instructions.md) and [rules](../../rules.md). Record results with [the template](assets/statistical_findings.md).

If the plan is missing, not approved, or out of date, return to [statistical-planning](../statistical-planning/SKILL.md).

## 1. Check the inputs

- Build the list of records the plan includes separately from the analysis table. Reuse reviewed queries where they fit.
- Compare the two with `reconcile_population` in the [helpers](scripts/stats_helpers.py), including group assignments and totals. A table can look clean and still be missing records.
- Check missing values, repeats, and group overlap with `input_summary`.
- If records cannot be matched by ID, compare independent counts or totals and state what that cannot show.
- Confirm that each row is one planned unit, or that the method accounts for repeats.
- If anything differs without an explanation, stop before running the method. Show what differs, who is affected, and the decision needed.

## 2. Run the method

- Use the [helpers](../statistical-planning/references/method_guide.md#helper-functions) where they fit the plan. Otherwise use SciPy or statsmodels with explicit settings, and make missing values raise an error.
- Save the code, settings, versions, seed, and warnings.
- Verify each estimate behind a conclusion with a separate calculation. Rerunning the same code does not count.

## 3. Test the result

- Check the assumptions that matter for this method. Record whether each was verified, inspected, or left unresolved, and its impact.
- Trace influential observations to their source records and show how much they move the result.
- Run the planned sensitivity checks, changing one choice at a time.
- If the data can test an open question, test it.
- If a change also alters which records are analyzed, run the earlier method on the same records too. Say who entered or left and how much of the shift they explain.
- If the question, method, or interpretation needs to change, pause for a decision. Keep the original result.

## 4. Interpret

- Give the estimate and interval first, with the population and period. Say what the interval covers.
- Compare it with the result agreed to matter. If none was agreed, say that importance is open.
- If comparing groups, judge direction and practical importance [separately](../statistical-planning/references/method_guide.md#reading-an-interval).
- When you cite a share or count for one group, show the same figure for the comparison group.
- If a difference matters, show what drives it, such as how often or how much.
- Check that the analysis answers the original question. Explain what the result means for the decision, and what it leaves unresolved.

## 5. Close the round

- Carry each assumed or unresolved item from the plan into the findings as tested, still open, or no longer relevant.
- Complete the wording check in the findings, then update the report.
- Recommend more work only if it could change the decision. An inconclusive result is not a reason to search subgroups.
- Summarize in chat and record the data scientist's decision.
