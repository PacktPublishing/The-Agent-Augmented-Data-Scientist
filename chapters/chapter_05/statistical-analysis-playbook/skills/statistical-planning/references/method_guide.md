# Method guide

Starting points, not a fixed list. Choose from the question and how the observations are related. Time-series, survival, hierarchical, Bayesian, or equivalence methods may fit better; name the specialist guidance they need.

## Questions to ask first

- What is the independent unit, and do records repeat within it?
- Is the outcome continuous, binary, a count, or a time to an event?
- Does the question need an estimate, a comparison, or an adjusted relationship?
- What would a more complex method add?

## Estimating a characteristic

| Approach | Useful for | What needs attention |
|---|---|---|
| Mean with a confidence interval | An average, such as margin per customer | Influential values, missing values, related records |
| Proportion with a Wilson interval | How often an outcome occurs | Valid denominator, consistent outcome definition |
| Median or percentile with a bootstrap interval | A position in a distribution | Whether that position answers the question |

## Comparing groups or conditions

| Approach | Useful for | What needs attention |
|---|---|---|
| Welch's interval and t-test | Two independent means | Independence, influential values |
| Newcombe interval | Two independent proportions | Valid denominators, enough events and non-events |
| Paired interval and t-test, or McNemar's test for binary outcomes | Linked measurements, such as before and after | Correct pairing, incomplete pairs; a change over time is not evidence of its cause |

## Examining relationships

| Approach | Useful for | What needs attention |
|---|---|---|
| Pearson or Spearman correlation | Strength of a linear or monotonic association | Shape of the relationship, influential points |
| Linear regression | An average outcome with several characteristics | What the coefficient compares, robust or clustered standard errors |
| Logistic regression | A binary outcome with several characteristics | Outcome coding; report a difference in probability, not only odds ratios |

## Helper functions

Tested functions in [stats_helpers.py](../../statistical-analysis/scripts/stats_helpers.py). Read a function's documentation before using it.

| Purpose | Functions |
|---|---|
| Check the inputs | `input_summary`, `reconcile_population` |
| Calculate | `compare_means`, `compare_proportions`, `bootstrap_difference` (also for several records per unit), `fit_ols` |
| Read an interval | `interpret_interval` |

With SciPy or statsmodels directly, set `nan_policy='raise'` or `missing='raise'`.

## Reading an interval

Judge direction and practical importance separately.

| Direction | When the interval |
|---|---|
| Positive or negative | Lies wholly on one side of zero (one for a ratio) |
| Uncertain | Includes zero (one for a ratio) |

| Practical importance | When the interval |
|---|---|
| Meaningful | Lies wholly outside the range agreed as too small to matter |
| Negligible | Lies wholly inside it |
| Unresolved | Includes values both inside and outside it |
| Not established | Has no agreed range to compare with |

A negligible reading is not a formal equivalence test. Plan one if the claim is that groups are equivalent.

Example: with -5 to 5 agreed as too small to matter, an interval of -2 to 3 has an uncertain direction but is negligible. An interval of -12 to 3 is uncertain and unresolved.

For a single estimate, compare the interval with the limit that matters, such as a 5% planning limit. State whether it lies below, above, or across it.
