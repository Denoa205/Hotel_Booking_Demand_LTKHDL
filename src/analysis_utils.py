"""So sánh trong cùng ô điều kiện và khoảng tin cậy bootstrap theo cụm."""

import numpy as np
import pandas as pd


def matched_gap(data, group_col, group_a, group_b, cell_cols, value_col, min_n=1,
                min_clusters=1, fixed_weights=None):
    """So sánh trung bình value_col giữa nhóm A và B trong cùng ô cell_cols."""
    sub = data[data[group_col].isin([group_a, group_b])]
    stats = {'n': (value_col, 'size'), 'mean': (value_col, 'mean')}
    if 'cluster_id' in sub.columns:                      # số cụm khác nhau của nhóm trong ô
        stats['k'] = ('cluster_id', 'nunique')
    elif min_clusters > 1:
        raise ValueError('Cần cột cluster_id khi min_clusters > 1')
    cells = sub.groupby(cell_cols + [group_col], observed=True).agg(**stats).unstack(group_col)
    table = pd.DataFrame({f'{stat}_{side}': cells[(stat, grp)] for stat in stats
                          for side, grp in [('a', group_a), ('b', group_b)]})
    table = table.dropna(subset=['n_a', 'n_b'])          # chỉ giữ ô có cả hai nhóm
    if fixed_weights is None:
        keep = (table['n_a'] >= min_n) & (table['n_b'] >= min_n)
        if 'k_a' in table:
            keep &= (table['k_a'] >= min_clusters) & (table['k_b'] >= min_clusters)
        table = table[keep].copy()
        table['weight'] = table['n_a'] + table['n_b']
    else:                                                # đúng tập ô và trọng số cho trước
        table = table.reindex(fixed_weights.index)
        if table[['n_a', 'n_b']].isna().any().any():
            raise ValueError('Có ô trong fixed_weights không chứa đủ hai nhóm')
        table['weight'] = fixed_weights
    if table.empty:
        raise ValueError('Không có ô nào chứa đủ cả hai nhóm')
    table['diff'] = table['mean_a'] - table['mean_b']
    mean_a = np.average(table['mean_a'], weights=table['weight'])
    mean_b = np.average(table['mean_b'], weights=table['weight'])
    n_group = sub[group_col].value_counts()
    summary = {'mean_a': mean_a, 'mean_b': mean_b, 'diff': mean_a - mean_b,
               'rel_diff_pct': (mean_a / mean_b - 1) * 100,
               'n_cells': len(table), 'n_cells_all': len(cells),
               'rows_all': len(sub), 'rows_kept': int(table['n_a'].sum() + table['n_b'].sum()),
               'cover_a_pct': table['n_a'].sum() / n_group[group_a] * 100,
               'cover_b_pct': table['n_b'].sum() / n_group[group_b] * 100}
    return summary, table

def bootstrap_gap(data, group_col, group_a, group_b, cell_cols, value_col,
                  min_n=1, min_clusters=2, n_boot=1000, seed=2026):
    """CI 95% cho matched_gap: rút lại cụm trong từng ô × nhóm, giữ cố định tập ô và trọng số."""
    _, table = matched_gap(data, group_col, group_a, group_b, cell_cols, value_col,
                           min_n, min_clusters)
    sub = data[data[group_col].isin([group_a, group_b])]
    sub = sub[sub.set_index(cell_cols).index.isin(table.index)]
    sub = sub.assign(_bootstrap_cell=sub.groupby(cell_cols, observed=True).ngroup(),
                     _bootstrap_is_a=(sub[group_col] == group_a).astype(int))
    weight = (table['weight'].reindex(sub.groupby(cell_cols, observed=True).size().index)
                              .to_numpy())
    clusters = (sub.groupby('cluster_id')
                   .agg(cell=('_bootstrap_cell', 'first'), is_a=('_bootstrap_is_a', 'first'),
                        n=(value_col, 'size'), total=(value_col, 'sum')))
    clusters['stratum'] = 2 * clusters['cell'] + clusters['is_a']   # tầng = ô × nhóm
    clusters = clusters.sort_values('stratum', kind='stable')
    stratum = clusters['stratum'].to_numpy()
    n, total = clusters['n'].to_numpy(), clusters['total'].to_numpy(dtype=float)
    size = np.bincount(stratum, minlength=2 * len(weight))          # số cụm của mỗi tầng
    start = np.r_[0, np.cumsum(size)[:-1]]
    assert not np.isnan(weight).any() and (size >= min_clusters).all()
    rng = np.random.default_rng(seed)
    diffs, rels = np.empty(n_boot), np.empty(n_boot)
    for b in range(n_boot):
        # mỗi vị trí cụm được thay bằng một cụm rút ngẫu nhiên trong cùng ô × nhóm
        pick = start[stratum] + (rng.random(len(stratum)) * size[stratum]).astype(int)
        rows = np.bincount(stratum, weights=n[pick], minlength=len(size)).reshape(-1, 2)
        sums = np.bincount(stratum, weights=total[pick], minlength=len(size)).reshape(-1, 2)
        mean_b, mean_a = weight @ (sums / rows) / weight.sum()
        diffs[b], rels[b] = mean_a - mean_b, (mean_a / mean_b - 1) * 100
    assert np.isfinite(diffs).all() and np.isfinite(rels).all()
    return {'diff_ci_low': np.percentile(diffs, 2.5), 'diff_ci_high': np.percentile(diffs, 97.5),
            'rel_ci_low': np.percentile(rels, 2.5), 'rel_ci_high': np.percentile(rels, 97.5),
            'n_clusters': len(stratum)}
