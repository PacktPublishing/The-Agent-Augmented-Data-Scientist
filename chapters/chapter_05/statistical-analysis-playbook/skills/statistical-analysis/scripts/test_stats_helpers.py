"""Verification cases for stats_helpers.py.

Each case checks a result known independently of the helpers (a hand calculation, a published
example, or another library), or reproduces a failure found in review so it cannot return.

Run with: python3 -m pytest test_stats_helpers.py   (or: python3 test_stats_helpers.py)
"""
import math

import numpy as np
import pandas as pd
from scipy import stats

from stats_helpers import (bootstrap_difference, compare_means, compare_proportions, fit_ols, input_summary,
                           interpret_interval, reconcile_population)

Z95 = stats.norm.ppf(0.975)


def _raises(call, fragment):
    """Check that call() raises a ValueError whose message contains fragment."""
    try:
        call()
    except ValueError as error:
        assert fragment in str(error), f'Unexpected message: {error}'
        return
    raise AssertionError(f'Expected a ValueError mentioning {fragment!r}.')


def test_welch_matches_hand_calculation_and_scipy():
    a, b = [1, 2, 3, 4, 5], [2, 4, 6, 8, 10]
    result = compare_means(a, b)
    # Hand calculation: variances 2.5 and 10, standard error sqrt(0.5 + 2), Welch df 6.25 / 1.0625.
    assert math.isclose(result['difference'], -3.0)
    assert math.isclose(result['t'], -3.0 / math.sqrt(2.5), rel_tol=1e-12)
    assert math.isclose(result['df'], 6.25 / 1.0625, rel_tol=1e-12)
    reference = stats.ttest_ind(a, b, equal_var=False)
    interval = reference.confidence_interval(0.95)
    assert math.isclose(result['p_value'], reference.pvalue, rel_tol=1e-9)
    assert math.isclose(result['ci_low'], interval.low, rel_tol=1e-9)
    assert math.isclose(result['ci_high'], interval.high, rel_tol=1e-9)


def test_welch_rejects_missing_values():
    try:
        compare_means([1, 2, float('nan')], [1, 2, 3])
    except ValueError:
        return
    raise AssertionError('Missing values should be rejected.')


def test_newcombe_interval_matches_published_example():
    # Newcombe (1998), Statistics in Medicine 17:873-890, example 56/70 vs 48/80, method 10.
    result = compare_proportions(56, 70, 48, 80)
    assert math.isclose(result['difference'], 0.2)
    assert round(result['ci_low'], 4) == 0.0524
    assert round(result['ci_high'], 4) == 0.3339


def test_bootstrap_keeps_units_together_and_is_reproducible():
    rng = np.random.default_rng(0)
    rows = []
    for unit in range(60):
        group = 'a' if unit < 30 else 'b'
        level = 10 if group == 'a' else 7
        for _ in range(rng.integers(1, 4)):
            rows.append({'unit': unit, 'group': group, 'value': level + rng.normal()})
    table = pd.DataFrame(rows)
    first = bootstrap_difference(table, 'value', 'group', 'a', 'b', unit='unit', n_resamples=500)
    second = bootstrap_difference(table, 'value', 'group', 'a', 'b', unit='unit', n_resamples=500)
    assert first['ci_low'] == second['ci_low'] and first['ci_high'] == second['ci_high']
    assert first['units_a'] == 30 and first['units_b'] == 30
    assert first['ci_low'] < first['difference'] < first['ci_high']


def test_bootstrap_rejects_units_in_both_groups():
    table = pd.DataFrame({'unit': [1, 1, 2], 'group': ['a', 'b', 'b'], 'value': [1.0, 2.0, 3.0]})
    try:
        bootstrap_difference(table, 'value', 'group', 'a', 'b', unit='unit', n_resamples=10)
    except ValueError:
        return
    raise AssertionError('Units in both groups should be rejected.')


def test_input_summary_flags_duplicates_overlap_and_missing():
    table = pd.DataFrame({'unit': [1, 1, 2, 3], 'group': ['a', 'b', 'b', 'a'], 'value': [1.0, None, 2.0, 3.0]})
    summary = input_summary(table, 'unit', group='group', columns=['value'])
    assert summary['units'] == 3 and summary['duplicated_units'] == 1
    assert summary['units_in_several_groups'] == 1
    assert summary['missing'] == {'value': 1} and summary['complete_rows'] == 3


def test_ols_matches_group_means_and_rejects_missing_values():
    table = pd.DataFrame({'y': [1.0, 2.0, 3.0, 6.0, 7.0, 8.0, 5.0],
                          'member': [0, 0, 0, 1, 1, 1, 1],
                          'age': [30, 40, 50, 30, 40, 50, None]})
    simple = fit_ols('y ~ member', table)
    # A regression on one binary variable reproduces the difference in group means (6.5 - 2.0).
    expected = table[table.member == 1].y.mean() - table[table.member == 0].y.mean()
    assert math.isclose(simple['coefficients'].loc['member', 'estimate'], expected, rel_tol=1e-12)
    assert simple['rows_supplied'] == simple['rows_used'] == 7 and simple['rows_dropped'] == 0
    _raises(lambda: fit_ols('y ~ member + age', table), "'age': 1")
    # The analyst applies the agreed treatment first; the helper then uses every row supplied.
    assert fit_ols('y ~ member + age', table.dropna(subset=['age']))['rows_used'] == 6


# Inputs that would make a result wrong raise an error; the helpers never change the sample.

def test_welch_rejects_infinite_values_empty_groups_and_invalid_confidence():
    _raises(lambda: compare_means([1, 2, np.inf], [1, 2, 3]), 'infinite')
    _raises(lambda: compare_means([], [1, 2, 3]), 'at least one value')
    _raises(lambda: compare_means([1, 2, 3], [4, 5, 6], confidence=95), 'between 0 and 1')


def test_welch_returns_the_difference_without_an_interval_when_spread_is_unavailable():
    single = compare_means([5], [1, 2, 3])
    assert single['difference'] == 3.0 and single['ci_low'] is None and single['p_value'] is None
    assert single['warnings']
    constant = compare_means([2, 2, 2], [2, 2, 2])
    assert constant['difference'] == 0.0 and constant['ci_low'] is None and constant['warnings']


def test_welch_with_one_constant_group_uses_the_other_groups_spread():
    # Hand calculation: only b varies (variance 1, n 3), so the standard error is sqrt(1/3) and
    # Welch's degrees of freedom reduce to n_b - 1 = 2.
    result = compare_means([2, 2, 2], [1, 2, 3])
    margin = stats.t.ppf(0.975, 2) * math.sqrt(1 / 3)
    assert math.isclose(result['df'], 2.0)
    assert math.isclose(result['ci_low'], -margin) and math.isclose(result['ci_high'], margin)


def test_proportions_reject_impossible_counts():
    # Previously 12 events out of 10 returned a difference of 0.9 with p = 0.000003.
    _raises(lambda: compare_proportions(12, 10, 3, 10), 'more events')
    _raises(lambda: compare_proportions(-1, 10, 3, 10), 'whole number')
    _raises(lambda: compare_proportions(2.5, 10, 3, 10), 'whole number')
    _raises(lambda: compare_proportions(0, 0, 3, 10), 'denominator of zero')


def test_proportions_without_events_keep_the_interval_but_not_the_test():
    # With no events, each Wilson upper limit is z^2 / (n + z^2), and the Newcombe limits use them directly.
    result = compare_proportions(0, 50, 0, 60)
    assert result['difference'] == 0.0 and result['p_value'] is None and result['warnings']
    assert math.isclose(result['ci_low'], -Z95 ** 2 / (60 + Z95 ** 2), rel_tol=1e-6)
    assert math.isclose(result['ci_high'], Z95 ** 2 / (50 + Z95 ** 2), rel_tol=1e-6)


def test_bootstrap_rejects_missing_outcomes():
    # Review of PR 21: rows with a missing outcome were dropped without notice.
    table = pd.DataFrame({'unit': [1, 2, 3, 4], 'group': ['a', 'a', 'b', 'b'], 'value': [1.0, None, 3.0, 4.0]})
    _raises(lambda: bootstrap_difference(table, 'value', 'group', 'a', 'b', unit='unit', n_resamples=10), 'missing')


def test_bootstrap_ignores_unused_categories_of_a_categorical_unit():
    # Review of PR 21: unused categories were counted as units and the interval was undefined.
    # The same IDs stored as text and as a category must give identical results.
    ids = list('abcdef')
    as_text = pd.DataFrame({'unit': ids, 'group': ['m'] * 3 + ['n'] * 3, 'value': [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]})
    as_category = as_text.assign(unit=pd.Categorical(ids, categories=ids + ['x', 'y', 'z']))
    text = bootstrap_difference(as_text, 'value', 'group', 'm', 'n', unit='unit', n_resamples=200)
    category = bootstrap_difference(as_category, 'value', 'group', 'm', 'n', unit='unit', n_resamples=200)
    assert category['units_a'] == 3 and category['units_b'] == 3
    assert category['ci_low'] is not None and category['ci_low'] == text['ci_low']
    assert category['ci_high'] == text['ci_high']


def test_bootstrap_rejects_missing_unit_ids_instead_of_dropping_rows():
    # Dropping the unlabeled row would turn a difference of +6 into -3.5.
    table = pd.DataFrame({'unit': ['a', 'b', None, 'd', 'e', 'f'], 'group': ['m'] * 3 + ['n'] * 3,
                          'value': [1.0, 2.0, 30.0, 4.0, 5.0, 6.0]})
    _raises(lambda: bootstrap_difference(table, 'value', 'group', 'm', 'n', unit='unit', n_resamples=10),
            "no 'unit' value")


def test_bootstrap_rejects_unknown_or_missing_groups_and_invalid_settings():
    table = pd.DataFrame({'unit': [1, 2, 3, 4], 'group': ['a', 'a', 'b', 'b'], 'value': [1.0, 2.0, 3.0, 4.0]})
    _raises(lambda: bootstrap_difference(table, 'value', 'group', 'a', 'z', n_resamples=10), 'No rows have')
    unlabeled = table.assign(group=['a', None, 'b', 'b'])
    _raises(lambda: bootstrap_difference(unlabeled, 'value', 'group', 'a', 'b', n_resamples=10), "no 'group' value")
    _raises(lambda: bootstrap_difference(table, 'value', 'group', 'a', 'b', confidence=95), 'between 0 and 1')
    _raises(lambda: bootstrap_difference(table, 'value', 'group', 'a', 'b', n_resamples=0), 'positive whole number')


def test_bootstrap_needs_two_units_per_group_for_an_interval():
    table = pd.DataFrame({'unit': [1, 1, 2, 3], 'group': ['a', 'a', 'b', 'b'], 'value': [1.0, 3.0, 3.0, 4.0]})
    result = bootstrap_difference(table, 'value', 'group', 'a', 'b', unit='unit', n_resamples=10)
    assert result['difference'] == 2.0 - 3.5 and result['ci_low'] is None and result['warnings']


def test_bootstrap_keeps_the_per_row_target_when_resampling_units():
    # Customer x has three orders of 10 and customer y one order of 2. The mean per order is 8;
    # averaging each customer's orders first would give 6 and answer a different question.
    table = pd.DataFrame({'customer': ['x', 'x', 'x', 'y', 'z', 'w'], 'group': ['a'] * 4 + ['b'] * 2,
                          'margin': [10.0, 10.0, 10.0, 2.0, 4.0, 4.0]})
    result = bootstrap_difference(table, 'margin', 'group', 'a', 'b', unit='customer', n_resamples=50)
    assert result['difference'] == 8.0 - 4.0
    assert result['units_a'] == 2 and result['rows_a'] == 4


def test_input_summary_reports_missing_ids_groups_and_infinite_values():
    table = pd.DataFrame({'unit': [1, 1, 2, None, 4], 'group': ['a', 'a', None, 'b', 'b'],
                          'value': [1.0, 2.0, np.inf, 3.0, 4.0]})
    summary = input_summary(table, 'unit', group='group', columns=['value'])
    assert summary['missing_unit_ids'] == 1 and summary['missing_group'] == 1
    assert summary['infinite'] == {'value': 1}
    assert summary['rows_per_unit'] == {'min': 1, 'median': 1.0, 'max': 2}
    # Missing ID, repeated unit, missing group, and infinite value.
    assert len(summary['flags']) == 4


def test_input_summary_counts_only_observed_categories():
    ids = pd.Categorical(['a', 'b', 'c'], categories=['a', 'b', 'c', 'x', 'y'])
    summary = input_summary(pd.DataFrame({'unit': ids, 'group': ['m', 'm', 'n']}), 'unit', group='group')
    assert summary['units'] == 3 and summary['rows_per_unit']['max'] == 1 and summary['flags'] == []


def test_ols_rejects_infinite_values_and_unusable_cluster_settings():
    table = pd.DataFrame({'y': [1.0, 2.0, 3.0, 4.0, 5.0, 6.0], 'x': [0, 1, 0, 1, 0, 1],
                          'customer': ['a', 'a', 'b', 'b', 'c', None]})
    _raises(lambda: fit_ols('y ~ x', table.assign(y=[1.0, 2.0, np.inf, 4.0, 5.0, 6.0])), 'Infinite')
    _raises(lambda: fit_ols('y ~ x', table, cov_type='cluster', cluster='customer'), "no 'customer' value")
    _raises(lambda: fit_ols('y ~ x', table, cluster='customer'), "cov_type is not 'cluster'")


def test_ols_rejects_rows_lost_in_the_formula_and_flags_dependent_variables():
    table = pd.DataFrame({'y': [1.0, 2.0, 3.0, 6.0, 7.0, 8.0, 5.0], 'member': [0, 0, 0, 1, 1, 1, 1],
                          'balance': [30, 40, 50, 30, 40, 50, -1], 'flat': [1] * 7})
    _raises(lambda: fit_ols('y ~ member + np.log(balance)', table), '1 row(s) without a usable value')
    redundant = fit_ols('y ~ member + flat', table)
    assert any('linearly dependent' in w for w in redundant['warnings'])


# Reconciling an analysis table with an expected population built separately.

def test_reconciliation_finds_units_an_inner_join_dropped():
    # Review of PR 21: an inner join dropped units with no events, and the table still looked clean.
    expected = pd.DataFrame({'unit': range(1, 11), 'group': ['a'] * 5 + ['b'] * 5})
    events = pd.DataFrame({'unit': [1, 2, 3, 4, 6, 7, 8], 'value': [5.0, 6.0, 7.0, 8.0, 3.0, 4.0, 2.0]})
    dropped = expected.merge(events, on='unit', how='inner')
    assert input_summary(dropped, 'unit', group='group', columns=['value'])['flags'] == []
    result = reconcile_population(expected, dropped, 'unit', compare=['group'])
    assert not result['matches'] and result['missing_units'] == 3
    assert result['missing_by'] == {'group': {'a': 1, 'b': 2}}
    # Counting units without events as zero is the plan's definition, applied explicitly.
    kept = expected.merge(events, on='unit', how='left').fillna({'value': 0.0})
    assert reconcile_population(expected, kept, 'unit', compare=['group'])['matches']


def test_reconciliation_finds_repeated_units_and_totals_that_do_not_match():
    expected = pd.DataFrame({'unit': [1, 2, 3], 'group': ['a', 'a', 'b']})
    per_unit = pd.DataFrame({'unit': [1, 2, 3], 'value': [10.0, 20.0, 30.0]})
    detail = pd.DataFrame({'unit': [1, 1, 2, 3, 3, 3]})
    correct = expected.merge(per_unit, on='unit')
    assert reconcile_population(expected, correct, 'unit', totals={'value': 60.0})['matches']
    # Joining a unit-level value onto detail rows repeats it once per row.
    repeated = detail.merge(per_unit, on='unit')
    assert reconcile_population(expected, repeated, 'unit')['repeated_units'] == 2
    # Summing those rows back to one per unit keeps every unit but inflates the total.
    inflated = repeated.groupby('unit', as_index=False)['value'].sum()
    result = reconcile_population(expected, inflated, 'unit', totals={'value': 60.0})
    assert result['missing_units'] == 0 and result['totals']['value']['analyzed'] == 130.0
    assert not result['matches']


def test_reconciliation_finds_values_changed_on_the_way():
    expected = pd.DataFrame({'unit': [1, 2, 3, 4], 'member': [True, False, False, True]})
    as_text = pd.DataFrame({'unit': [1, 2, 3, 4], 'member': ['True', 'False', 'False', 'True']})
    converted = as_text.assign(member=as_text['member'].astype(bool))  # any non-empty text becomes True
    result = reconcile_population(expected, converted, 'unit', compare=['member'])
    assert result['differing_values'] == {'member': 2} and not result['matches']


def test_reconciliation_finds_unexpected_units_rows_without_ids_and_mismatched_id_types():
    expected = pd.DataFrame({'unit': [1, 2, 3]})
    result = reconcile_population(expected, pd.DataFrame({'unit': [1, 2, 3, 99, None]}), 'unit')
    assert result['unexpected_units'] == 1 and result['rows_without_unit'] == 1 and len(result['flags']) == 2
    as_text = reconcile_population(expected, pd.DataFrame({'unit': ['1', '2', '3']}), 'unit')
    assert as_text['missing_units'] == 3 and any('No unit values match' in f for f in as_text['flags'])


def test_reconciliation_rejects_a_broken_reference():
    analyzed = pd.DataFrame({'unit': [1, 2]})
    _raises(lambda: reconcile_population(pd.DataFrame({'unit': [1, None]}), analyzed, 'unit'), "have no 'unit' value")
    _raises(lambda: reconcile_population(pd.DataFrame({'unit': [1, 1]}), analyzed, 'unit'), "repeat a 'unit' value")
    _raises(lambda: reconcile_population(pd.DataFrame({'unit': [1, 2]}), analyzed, 'unit', compare=['group']),
            'Columns not found')


# Reading an interval for direction and practical importance.

def test_interval_readings_separate_direction_from_practical_importance():
    # Review of PR 21: with -5 to 5 negligible, an interval of -2 to 3 fitted two overlapping categories.
    cases = {(-2, 3): ('uncertain', 'negligible'), (-12, 3): ('uncertain', 'unresolved'),
             (1, 3): ('positive', 'negligible'), (2, 10): ('positive', 'unresolved'),
             (6, 12): ('positive', 'meaningful'), (-12, -6): ('negative', 'meaningful')}
    for (low, high), expected in cases.items():
        result = interpret_interval(low, high, negligible=(-5, 5))
        assert (result['direction'], result['practical_importance']) == expected, (low, high)
    assert 'too small to matter' in interpret_interval(-2, 3, negligible=(-5, 5))['reading']


def test_interval_reading_handles_limits_ratios_uneven_ranges_and_no_range():
    # The negligible range includes its limits, so an interval that touches it is unresolved.
    assert interpret_interval(5, 10, negligible=(-5, 5))['practical_importance'] == 'unresolved'
    ratio = interpret_interval(1.10, 1.30, negligible=(0.95, 1.05), reference=1)
    assert (ratio['direction'], ratio['practical_importance']) == ('positive', 'meaningful')
    uneven = interpret_interval(-4, -1, negligible=(-3, 5))
    assert (uneven['direction'], uneven['practical_importance']) == ('negative', 'unresolved')
    no_range = interpret_interval(96.2, 250.0)
    assert (no_range['direction'], no_range['practical_importance']) == ('positive', 'not established')


def test_interval_reading_rejects_missing_reversed_or_inconsistent_inputs():
    _raises(lambda: interpret_interval(None, 3), 'no interval to interpret')
    _raises(lambda: interpret_interval(3, -2), 'is above')
    _raises(lambda: interpret_interval(1, 3, negligible=(2, 5)), 'must include the reference')
    _raises(lambda: interpret_interval(1, 3, negligible=5), '(lower, upper) pair')


if __name__ == '__main__':
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_')]
    for test in tests:
        test()
        print('PASS', test.__name__)
    print(f'{len(tests)} checks passed')
