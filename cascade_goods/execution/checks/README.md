# Shared checks

Reviewed queries that any playbook can use to confirm that the right records reach an analysis.

| Check | Question it answers | Output |
|---|---|---|
| [keys_and_joins.sql](keys_and_joins.sql) | Are the keys unique, and does every record link to its parent? | One count per check. Explain any count above zero. |
| [eligible_customers.sql](eligible_customers.sql) | Which customers count, under the [registry's shared rules](../../context/metric_registry.md#shared-rules)? | One `customer_id` per row |
| [Purchase metrics](../metrics/run_purchase_metrics.py) | Do order counts and value match the reviewed metrics? | Metric totals for a period |

## Using them

1. Run `keys_and_joins.sql` on the source tables.
2. Start from `eligible_customers.sql` and add the analysis's own conditions, such as signup date. This is the expected list.
3. Build the analysis table separately.
4. Compare the two, for example with `reconcile_population` in the Chapter 5 [helpers](../../../chapters/chapter_05/statistical-analysis-playbook/skills/statistical-analysis/scripts/stats_helpers.py). Stop on any difference you cannot explain.

If the analysis table also starts from `eligible_customers.sql`, a mistake in that query will not show up.

## Adding a check

Add one when several analyses have needed it, not after a single case. Include a test in [`evaluation/`](../../evaluation/) with a small example it should catch, and have the file owner review it.
