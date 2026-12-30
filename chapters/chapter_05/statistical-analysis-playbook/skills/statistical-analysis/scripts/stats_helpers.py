"""Small, explicit helpers for the Statistical Analysis Playbook.

Each function returns a dictionary of counts, estimates, intervals, settings, and warnings so the
result can be saved as evidence and checked independently. Requires pandas, numpy, scipy, and
statsmodels. The helpers run the calculation; choosing a suitable method and interpreting the
result remain with the analyst.

The helpers never drop, fill, or reassign records on their own. Inputs that would make a result
wrong, such as missing or infinite values, missing identifiers, or impossible counts, raise a
ValueError that names the problem. When the estimate is valid but an interval or test cannot be
computed, those fields are None and a warning explains why.

Functions:
    input_summary         Units, rows per unit, duplicates, group overlap, and missing or infinite values.
    reconcile_population  Whether the intended units, values, and totals reached an analysis table.
    compare_means        Welch's interval and t-test for two independent means.
    compare_proportions   Difference in two independent proportions with a Newcombe interval.
    bootstrap_difference  Percentile bootstrap interval for a difference, resampling independent units.
    fit_ols               Linear regression with robust or clustered errors, and influence.
    interpret_interval    Direction and practical importance of an interval, assessed separately.
"""
import math
import numbers
import re
import warnings

import numpy as np
import pandas as pd
import scipy
import statsmodels
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.proportion import confint_proportions_2indep, proportions_ztest

SEED = 42


def _versions():
    return {'numpy': np.__version__, 'pandas': pd.__version__, 'scipy': scipy.__version__,
            'statsmodels': statsmodels.__version__}


def _check_confidence(confidence):
    if isinstance(confidence, bool) or not isinstance(confidence, numbers.Real) or not 0 < confidence < 1:
        raise ValueError(f'confidence must be between 0 and 1, such as 0.95; got {confidence!r}.')


def _numeric(values, name):
    """Return values as a float array. Missing or infinite values are an error."""
    try:
        array = pd.to_numeric(pd.Series(values)).to_numpy(dtype=float, na_value=np.nan)
    except (TypeError, ValueError) as error:
        raise ValueError(f'{name} must be numeric.') from error
    missing, infinite = int(np.isnan(array).sum()), int(np.isinf(array).sum())
    if missing:
        raise ValueError(f'{name} has {missing} missing value(s); decide how to handle them before calling.')
    if infinite:
        raise ValueError(f'{name} has {infinite} infinite value(s); check how they were produced.')
    return array


def _count(value, name):
    """Return a whole-number count. Anything else is an error."""
    if (isinstance(value, (bool, np.bool_)) or not isinstance(value, numbers.Real) or not math.isfinite(value)
            or value < 0 or value != int(value)):
        raise ValueError(f'{name} must be a whole number of zero or more; got {value!r}.')
    return int(value)


def _infinite_counts(table, columns):
    """Infinite values per column, for float columns that have any."""
    counts = {}
    for column in columns:
        if pd.api.types.is_float_dtype(table[column]):
            n = int(np.isinf(table[column].to_numpy(dtype=float, na_value=np.nan)).sum())
            if n:
                counts[column] = n
    return counts


def _formula_columns(formula, table):
    """Columns of the table named in a model formula, including Q("...") names."""
    names = set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', formula))
    names |= set(re.findall(r'Q\(\s*["\'](.+?)["\']\s*\)', formula))
    return [column for column in table.columns if column in names]


def input_summary(table, unit, group=None, columns=None):
    """Describe an analysis table before running a method.

    Inputs: a DataFrame, the unit-of-analysis column, an optional group column, and the columns the
    method will use. Returns row and unit counts, rows per unit, repeated units, units found in
    more than one group, rows and units per group, missing and infinite values per column, and
    plain-language flags. Flags need a decision before the method runs; whether repeated units or
    units in several groups are expected depends on the plan.
    """
    columns = list(columns or [])
    ids = table[unit]
    rows_per_unit = table.groupby(unit, observed=True).size()
    summary = {
        'rows': int(len(table)),
        'units': int(ids.nunique()),
        'missing_unit_ids': int(ids.isna().sum()),
        'rows_per_unit': ({'min': int(rows_per_unit.min()), 'median': float(rows_per_unit.median()),
                           'max': int(rows_per_unit.max())} if len(rows_per_unit) else None),
        'duplicated_units': int(ids.dropna().duplicated().sum()),
        'missing': {c: int(table[c].isna().sum()) for c in columns},
        'infinite': _infinite_counts(table, columns),
    }
    if group is not None:
        summary['missing_group'] = int(table[group].isna().sum())
        groups_per_unit = table.groupby(unit, observed=True)[group].nunique()
        summary['units_in_several_groups'] = int((groups_per_unit > 1).sum())
        summary['rows_per_group'] = {str(k): int(v) for k, v in table[group].value_counts().items()}
        summary['units_per_group'] = {str(k): int(v) for k, v in
                                      table.groupby(group, observed=True)[unit].nunique().items()}
    complete = table[columns].notna().all(axis=1) if columns else pd.Series(True, index=table.index)
    summary['complete_rows'] = int(complete.sum())

    flags = []
    if summary['missing_unit_ids']:
        flags.append(f"{summary['missing_unit_ids']} row(s) have no {unit} value.")
    if summary['duplicated_units']:
        flags.append(f"{summary['duplicated_units']} row(s) repeat a {unit} already in the table; "
                     'confirm the plan expects repeated records.')
    if group is not None and summary['missing_group']:
        flags.append(f"{summary['missing_group']} row(s) have no {group} value.")
    if group is not None and summary['units_in_several_groups']:
        flags.append(f"{summary['units_in_several_groups']} {unit} value(s) appear in more than one group; "
                     'confirm the design expects this.')
    flags += [f'{n} missing value(s) in {c}.' for c, n in summary['missing'].items() if n]
    flags += [f'{n} infinite value(s) in {c}.' for c, n in summary['infinite'].items()]
    summary['flags'] = flags
    return summary


def _examples(ids, limit=5):
    """A few identifiers in a stable order, for the evidence file."""
    return [i.item() if hasattr(i, 'item') else i for i in sorted(ids, key=str)[:limit]]


def _same_values(expected_values, analyzed_values, tolerance):
    """Element-wise match of two aligned columns; missing matches missing, numbers within tolerance."""
    left = expected_values.astype(object).where(expected_values.notna(), None)
    right = analyzed_values.astype(object).where(analyzed_values.notna(), None)
    same = np.array([x == y for x, y in zip(left, right)], dtype=bool)
    numeric = [pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s)
               for s in (expected_values, analyzed_values)]
    if all(numeric):
        same |= np.isclose(expected_values.to_numpy(dtype=float, na_value=np.nan),
                           analyzed_values.to_numpy(dtype=float, na_value=np.nan), rtol=1e-9, atol=tolerance)
    return same


def reconcile_population(expected, analyzed, unit, compare=None, totals=None, tolerance=1e-6):
    """Check that the intended units reached an analysis table unchanged.

    A table can have unique identifiers, no missing values, and no overlapping groups and still
    hold the wrong units, so this compares it with a reference built separately.

    Inputs: expected, a DataFrame listing once each unit that should reach the analysis, built
    from the plan's eligibility rules and source records rather than from the analysis table;
    analyzed, the analysis table; the unit column, at the grain the analysis table should list
    once, such as a customer for a per-customer table or an order for a per-order table; optional
    compare columns whose values should match in both tables, such as the group; and optional
    totals, a mapping from a column of the analysis table to its total from an independent source.

    Returns counts of missing, unexpected, and repeated units and of rows without an identifier,
    compared values and totals that differ, missing and unexpected units by each compared column,
    a few example identifiers, plain-language flags, and matches, which is True only when nothing
    differs. The function reports and changes nothing. A reference with blank or repeated
    identifiers, or a column that is not found, is an error.
    """
    compare, totals = list(compare or []), dict(totals or {})
    for name, frame, needed in (('expected', expected, [unit] + compare),
                                ('analyzed', analyzed, [unit] + compare + list(totals))):
        absent = [c for c in needed if c not in frame.columns]
        if absent:
            raise ValueError(f'Columns not found in {name}: {absent}.')
    if expected.empty:
        raise ValueError('expected has no rows; build the expected population before reconciling.')
    reference = expected[unit]
    if reference.isna().any():
        raise ValueError(f'{int(reference.isna().sum())} row(s) in expected have no {unit!r} value; '
                         'the reference must identify every unit.')
    if reference.duplicated().any():
        raise ValueError(f'{int(reference.duplicated().sum())} row(s) in expected repeat a {unit!r} value; '
                         'the reference must list each unit once.')
    for column, value in totals.items():
        if isinstance(value, bool) or not isinstance(value, numbers.Real) or not math.isfinite(value):
            raise ValueError(f'The independent total for {column!r} must be a finite number; got {value!r}.')

    present = analyzed[analyzed[unit].notna()]
    rows_per_unit = present.groupby(unit, observed=True).size()
    expected_ids, analyzed_ids = set(reference), set(rows_per_unit.index)
    missing, unexpected = expected_ids - analyzed_ids, analyzed_ids - expected_ids
    repeated = set(rows_per_unit.index[rows_per_unit > 1])
    no_id = int(len(analyzed) - len(present))

    def by_column(frame, ids):
        rows = frame[frame[unit].isin(ids)].drop_duplicates(unit)
        return {c: {str(k): int(v) for k, v in rows[c].value_counts(dropna=False).items() if v} for c in compare}

    missing_by, unexpected_by = by_column(expected, missing), by_column(present, unexpected)
    matched_ids = expected_ids & analyzed_ids
    differing, differing_examples = {}, {}
    if compare and matched_ids:
        matched = expected.loc[reference.isin(matched_ids), [unit] + compare].merge(
            present.loc[present[unit].isin(matched_ids), [unit] + compare], on=unit,
            suffixes=('_expected', '_analyzed'))
        for column in compare:
            same = _same_values(matched[f'{column}_expected'], matched[f'{column}_analyzed'], tolerance)
            units = set(matched.loc[~same, unit])
            if units:
                differing[column], differing_examples[column] = len(units), _examples(units)

    total_results = {}
    for column, independent in totals.items():
        try:
            values = pd.to_numeric(analyzed[column]).to_numpy(dtype=float, na_value=np.nan)
        except (TypeError, ValueError) as error:
            raise ValueError(f'Column {column!r} must be numeric to compare its total.') from error
        actual = float(np.nansum(values))
        total_results[column] = {
            'expected': float(independent), 'analyzed': actual, 'difference': actual - float(independent),
            'matches': math.isclose(actual, independent, rel_tol=1e-9, abs_tol=tolerance),
            'missing_values': int(np.isnan(values).sum()),
        }

    def breakdown(counts):
        parts = [f'{c}: ' + ', '.join(f'{k} {v}' for k, v in values.items()) for c, values in counts.items() if values]
        return f" ({'; '.join(parts)})" if parts else ''

    flags = []
    if missing:
        flags.append(f'{len(missing)} expected unit(s) are missing from the analysis table{breakdown(missing_by)}.')
    if unexpected:
        flags.append(f'{len(unexpected)} unit(s) in the analysis table are not in the expected population'
                     f'{breakdown(unexpected_by)}.')
    if analyzed_ids and not matched_ids:
        flags.append(f'No {unit} values match; check that both tables store identifiers the same way '
                     f'(expected {expected[unit].dtype}, analyzed {analyzed[unit].dtype}).')
    if repeated:
        flags.append(f'{len(repeated)} unit(s) appear more than once in the analysis table.')
    if no_id:
        flags.append(f'{no_id} row(s) in the analysis table have no {unit} value.')
    for column, n in differing.items():
        flags.append(f'{column} differs for {n} unit(s) '
                     f'(expected {expected[column].dtype}, analyzed {analyzed[column].dtype}).')
    for column, result in total_results.items():
        if result['missing_values']:
            flags.append(f"{column} has {result['missing_values']} missing value(s) in the analysis table; "
                         'its total excludes them.')
        if not result['matches']:
            flags.append(f"Total {column} is {result['analyzed']:,.2f} in the analysis table but "
                         f"{result['expected']:,.2f} from the independent source.")
    return {
        'unit': unit, 'expected_units': int(len(reference)), 'analyzed_rows': int(len(analyzed)),
        'analyzed_units': len(analyzed_ids), 'matched_units': len(matched_ids),
        'missing_units': len(missing), 'unexpected_units': len(unexpected), 'repeated_units': len(repeated),
        'rows_without_unit': no_id, 'missing_by': missing_by, 'unexpected_by': unexpected_by,
        'differing_values': differing, 'totals': total_results,
        'examples': {'missing': _examples(missing), 'unexpected': _examples(unexpected),
                     'repeated': _examples(repeated), 'differing': differing_examples},
        'flags': flags, 'matches': not flags,
    }


def compare_means(a, b, confidence=0.95):
    """Welch's interval and t-test for mean(a) - mean(b) from two independent samples.

    Inputs: two array-likes of numeric values and the confidence level. Missing or infinite values
    and empty groups are an error, so exclusions are decided before calling. Returns group sizes,
    means, standard deviations, the difference, its interval, t, Welch degrees of freedom, the
    two-sided p-value, and warnings. With fewer than two values in a group, or no variation in
    either group, the difference is returned without an interval or test.
    """
    _check_confidence(confidence)
    a, b = _numeric(a, 'a'), _numeric(b, 'b')
    n_a, n_b = len(a), len(b)
    if n_a == 0 or n_b == 0:
        raise ValueError(f'Each group needs at least one value; got {n_a} and {n_b}.')
    difference = float(a.mean() - b.mean())
    result = {
        'method': "Welch's t interval and test", 'confidence': confidence,
        'n_a': n_a, 'n_b': n_b, 'mean_a': float(a.mean()), 'mean_b': float(b.mean()), 'sd_a': None, 'sd_b': None,
        'difference': difference, 'ci_low': None, 'ci_high': None, 't': None, 'df': None, 'p_value': None,
        'warnings': [], 'versions': _versions(),
    }
    if min(n_a, n_b) < 2:
        result['warnings'].append(f'A group has fewer than two values ({n_a} and {n_b}), so the spread, '
                                  'interval, and test are unavailable.')
        return result
    var_a, var_b = a.var(ddof=1), b.var(ddof=1)
    result['sd_a'], result['sd_b'] = float(np.sqrt(var_a)), float(np.sqrt(var_b))
    se = math.sqrt(var_a / n_a + var_b / n_b)
    if se == 0:
        result['warnings'].append('Neither group varies, so the interval and test are unavailable.')
        return result
    dof = (var_a / n_a + var_b / n_b) ** 2 / ((var_a / n_a) ** 2 / (n_a - 1) + (var_b / n_b) ** 2 / (n_b - 1))
    t_stat = difference / se
    margin = stats.t.ppf(0.5 + confidence / 2, dof) * se
    result.update({'ci_low': float(difference - margin), 'ci_high': float(difference + margin),
                   't': float(t_stat), 'df': float(dof), 'p_value': float(2 * stats.t.sf(abs(t_stat), dof))})
    return result


def compare_proportions(events_a, n_a, events_b, n_b, confidence=0.95):
    """Difference in two independent proportions, p_a - p_b.

    Inputs: event counts and denominators for each group and the confidence level. Returns the
    proportions, the difference, a Newcombe hybrid score interval, a two-sided pooled z-test
    p-value, and warnings. Denominators must include units without the event. Counts that are not
    whole numbers, zero denominators, and more events than units are an error. When no unit, or
    every unit, in both groups had the event, the interval is returned without the test.
    """
    _check_confidence(confidence)
    events_a, n_a = _count(events_a, 'events_a'), _count(n_a, 'n_a')
    events_b, n_b = _count(events_b, 'events_b'), _count(n_b, 'n_b')
    for label, events, n in (('a', events_a, n_a), ('b', events_b, n_b)):
        if n == 0:
            raise ValueError(f'Group {label} has a denominator of zero.')
        if events > n:
            raise ValueError(f'Group {label} has more events ({events}) than units ({n}); '
                             'check the counts and the denominator.')
    p_a, p_b = events_a / n_a, events_b / n_b
    result = {
        'method': 'Newcombe hybrid score interval; pooled two-proportion z-test', 'confidence': confidence,
        'events_a': events_a, 'n_a': n_a, 'events_b': events_b, 'n_b': n_b,
        'p_a': p_a, 'p_b': p_b, 'difference': p_a - p_b, 'ci_low': None, 'ci_high': None,
        'z': None, 'p_value': None, 'warnings': [], 'versions': _versions(),
    }
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', RuntimeWarning)
        low, high = confint_proportions_2indep(events_a, n_a, events_b, n_b, method='newcomb',
                                               compare='diff', alpha=1 - confidence)
    if np.isfinite(low) and np.isfinite(high):
        result['ci_low'], result['ci_high'] = float(low), float(high)
    else:
        result['warnings'].append('The Newcombe interval could not be computed for these counts.')
    pooled = (events_a + events_b) / (n_a + n_b)
    if 0 < pooled < 1:
        z_stat, p_value = proportions_ztest([events_a, events_b], [n_a, n_b])
        result['z'], result['p_value'] = float(z_stat), float(p_value)
    else:
        who = 'No unit in either group' if pooled == 0 else 'Every unit in both groups'
        result['warnings'].append(f'{who} had the event, so the z-test is unavailable.')
    return result


def bootstrap_difference(table, value, group, group_a, group_b, unit=None, statistic='mean',
                         n_resamples=2000, confidence=0.95, seed=SEED):
    """Percentile bootstrap interval for statistic(group_a) - statistic(group_b).

    Inputs: a DataFrame, the value column, the group column and the two group labels, an optional
    unit column, the statistic ('mean' or 'median'), resamples, confidence, and seed.

    The statistic is computed over rows, so each row carries equal weight and the table's grain
    sets the target quantity: one row per customer for a per-customer measure, one row per order
    for a per-order measure. With a unit column, whole units are resampled within each group with
    all their rows, so the interval reflects repeated records without changing the target. Each
    unit must belong to one group. Rows in other groups are not used and are counted in the result.
    Missing or infinite values, missing unit identifiers, and missing group labels are an error.
    """
    funcs = {'mean': np.mean, 'median': np.median}
    if statistic not in funcs:
        raise ValueError("statistic must be 'mean' or 'median'")
    _check_confidence(confidence)
    if isinstance(n_resamples, bool) or not isinstance(n_resamples, numbers.Integral) or n_resamples < 1:
        raise ValueError(f'n_resamples must be a positive whole number; got {n_resamples!r}.')
    if group_a == group_b:
        raise ValueError('group_a and group_b must be different labels.')
    func = funcs[statistic]
    data = table[[value, group] + ([unit] if unit else [])]
    no_group = int(data[group].isna().sum())
    if no_group:
        raise ValueError(f'{no_group} row(s) have no {group!r} value; assign or exclude them before calling.')
    compared = data[group].isin([group_a, group_b])
    rows_outside = int((~compared).sum())
    data = data[compared]
    for label in (group_a, group_b):
        if not (data[group] == label).any():
            raise ValueError(f'No rows have {group} == {label!r}.')
    data = data.assign(**{value: _numeric(data[value], f'Column {value!r}')})
    if unit:
        no_unit = int(data[unit].isna().sum())
        if no_unit:
            raise ValueError(f'{no_unit} row(s) in the compared groups have no {unit!r} value; '
                             'resolve them before calling.')
        if (data.groupby(unit, observed=True)[group].nunique() > 1).any():
            raise ValueError('Some units appear in both groups; resampling by unit would mix groups.')

    def blocks(label):
        part = data[data[group] == label]
        if unit:
            return [g.to_numpy() for _, g in part.groupby(unit, observed=True)[value]]
        return [np.array([v]) for v in part[value].to_numpy()]

    blocks_a, blocks_b = blocks(group_a), blocks(group_b)
    observed = func(np.concatenate(blocks_a)) - func(np.concatenate(blocks_b))
    result = {
        'method': f'Percentile bootstrap of the difference in {statistic}s',
        'resampling_unit': unit or 'row', 'n_resamples': n_resamples, 'seed': seed, 'confidence': confidence,
        'units_a': len(blocks_a), 'units_b': len(blocks_b),
        'rows_a': int(sum(len(b) for b in blocks_a)), 'rows_b': int(sum(len(b) for b in blocks_b)),
        'rows_outside_groups': rows_outside,
        'difference': float(observed), 'ci_low': None, 'ci_high': None, 'warnings': [], 'versions': _versions(),
    }
    if min(len(blocks_a), len(blocks_b)) < 2:
        result['warnings'].append(f"A group has fewer than two {unit or 'row'}s ({len(blocks_a)} and "
                                  f'{len(blocks_b)}), so resampling cannot reflect its variation; '
                                  'the interval is unavailable.')
        return result
    rng = np.random.default_rng(seed)
    draws = np.empty(n_resamples)
    for i in range(n_resamples):
        pick_a = rng.integers(0, len(blocks_a), len(blocks_a))
        pick_b = rng.integers(0, len(blocks_b), len(blocks_b))
        sample_a = np.concatenate([blocks_a[j] for j in pick_a])
        sample_b = np.concatenate([blocks_b[j] for j in pick_b])
        draws[i] = func(sample_a) - func(sample_b)
    tail = (1 - confidence) / 2 * 100
    low, high = np.percentile(draws, [tail, 100 - tail])
    result['ci_low'], result['ci_high'] = float(low), float(high)
    return result


def fit_ols(formula, table, cov_type='HC3', cluster=None, top_influential=5):
    """Fit a linear regression and report what reached the model.

    Inputs: a statsmodels formula, a DataFrame, the covariance type ('HC3' by default, or
    'cluster' with a cluster column), and how many influential rows to list. Returns the fitted
    model, rows supplied and used, coefficients with intervals, the most influential rows by Cook's
    distance, and warnings.
    Missing or infinite model values, missing cluster identifiers, and a cluster column without
    cov_type='cluster' are an error.
    """
    if cluster is not None and cov_type != 'cluster':
        raise ValueError("A cluster column was given but cov_type is not 'cluster'; "
                         "set cov_type='cluster' or omit the cluster column.")
    if cov_type == 'cluster' and cluster is None:
        raise ValueError("cov_type='cluster' needs a cluster column.")
    variables = _formula_columns(formula, table)
    infinite = _infinite_counts(table, variables)
    if infinite:
        raise ValueError(f'Infinite values in model variables {infinite}; check how they were produced.')
    missing = {c: int(table[c].isna().sum()) for c in variables if table[c].isna().any()}
    if missing:
        raise ValueError(f'Missing values in model variables {missing}; decide how to handle them before fitting.')
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        model = smf.ols(formula, table)
        used_index = model.data.row_labels
        rows_dropped = int(len(table) - model.nobs)
        if rows_dropped:
            raise ValueError(f'The formula left {rows_dropped} row(s) without a usable value, for example the log '
                             'of a negative number; resolve them before fitting.')
        if cov_type == 'cluster':
            groups = table.loc[used_index, cluster]
            no_cluster = int(groups.isna().sum())
            if no_cluster:
                raise ValueError(f'{no_cluster} row(s) used by the model have no {cluster!r} value; '
                                 'resolve them before fitting.')
            result = model.fit(cov_type='cluster', cov_kwds={'groups': groups})
        else:
            result = model.fit(cov_type=cov_type)
        intervals = result.conf_int()
        cooks = result.get_influence().cooks_distance[0]
    messages = []
    if np.linalg.matrix_rank(model.exog) < model.exog.shape[1]:
        messages.append('The model variables are linearly dependent, for example a variable that does not vary '
                        'or repeats another, so some coefficients are not identified.')
    undefined = [name for name in result.params.index
                 if not (np.isfinite(result.params[name]) and np.isfinite(result.bse[name]))]
    if undefined:
        messages.append(f'Estimates or standard errors are undefined for {undefined}.')
    messages += [str(w.message) for w in caught]
    coefficients = pd.DataFrame({'estimate': result.params, 'ci_low': intervals[0], 'ci_high': intervals[1],
                                 'p_value': result.pvalues})
    influential = pd.Series(cooks, index=used_index).sort_values(ascending=False).head(top_influential)
    return {
        'model': result, 'formula': formula, 'cov_type': cov_type,
        'rows_supplied': int(len(table)), 'rows_used': int(result.nobs), 'rows_dropped': rows_dropped,
        'coefficients': coefficients, 'r_squared': result.rsquared,
        'most_influential_rows': influential,
        'warnings': messages, 'versions': _versions(),
    }


def _real(value, name):
    """Return a finite number. Anything else is an error."""
    if value is None:
        raise ValueError(f'{name} is missing; there is no interval to interpret. Check the method warnings.')
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, numbers.Real) or not math.isfinite(value):
        raise ValueError(f'{name} must be a finite number; got {value!r}.')
    return float(value)


def interpret_interval(low, high, negligible=None, reference=0):
    """Read an interval for its direction and practical importance, as two separate assessments.

    Inputs: the interval limits; the negligible range agreed in the plan as (lower, upper), the
    differences too small to change the decision, which may be uneven and includes its limits; and
    the reference value of the scale, such as 0 for a difference or 1 for a ratio.

    Direction is positive or negative when the whole interval lies above or below the reference,
    and uncertain when it includes it. Practical importance is meaningful when the whole interval
    lies outside the negligible range, negligible when it lies inside, unresolved when it includes
    both, and not established when no range was agreed. The reading depends on the interval's
    confidence level. A negligible reading describes the interval; it is not a formal equivalence
    test. Returns both labels and a plain reading of each.
    """
    low, high, reference = _real(low, 'low'), _real(high, 'high'), _real(reference, 'reference')
    if low > high:
        raise ValueError(f'low ({low:g}) is above high ({high:g}).')
    if low > reference:
        direction, said = 'positive', f'The whole interval lies above {reference:g}, so the difference is positive.'
    elif high < reference:
        direction, said = 'negative', f'The whole interval lies below {reference:g}, so the difference is negative.'
    else:
        direction, said = 'uncertain', f'The interval includes {reference:g}, so the direction is uncertain.'

    if negligible is None:
        importance = 'not established'
        meaning = 'No negligible range was agreed, so whether the difference matters is open.'
    else:
        try:
            lower, upper = negligible
        except (TypeError, ValueError) as error:
            raise ValueError(f'negligible must be a (lower, upper) pair; got {negligible!r}.') from error
        lower, upper = _real(lower, 'negligible lower limit'), _real(upper, 'negligible upper limit')
        if not lower <= reference <= upper:
            raise ValueError(f'The negligible range ({lower:g}, {upper:g}) must include the reference value {reference:g}.')
        if lower <= low and high <= upper:
            importance = 'negligible'
            meaning = 'Every value in it lies within the negligible range, so any difference is too small to matter.'
        elif high < lower or low > upper:
            importance = 'meaningful'
            meaning = 'Every value in it lies outside the negligible range, so the difference is large enough to matter.'
        else:
            importance = 'unresolved'
            meaning = 'It includes both negligible and meaningful values, so whether the difference matters is unresolved.'
        negligible = (lower, upper)
    return {
        'interval': (low, high), 'reference': reference, 'negligible': negligible,
        'direction': direction, 'practical_importance': importance, 'reading': f'{said} {meaning}',
    }
