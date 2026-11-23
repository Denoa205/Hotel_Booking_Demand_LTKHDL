"""Hàm phân tích dùng chung cho các câu hỏi Q1–Q5 (tỷ lệ, chuẩn hóa, bootstrap theo cụm, cụm booking)."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

# Cụm booking SUY RA THEO QUY TẮC (không phải lô/đoàn đã được xác nhận – dữ liệu không có mã booking
# hay mã đoàn): các dòng cùng khách sạn, ngày đến, lead time (=> cùng ngày đặt suy ra), agent, company,
# phân khúc, kênh, loại đặt cọc và loại khách. Không dùng is_canceled, reservation_status,
# reservation_status_date. Lưu ý: "không dùng nhãn" KHÔNG có nghĩa mọi cột đều khả dụng lúc đặt phòng –
# deposit_type có available_at_booking = 'uncertain' trong data_dictionary.csv.
CLUSTER_COLUMNS = ["hotel", "arrival_date", "lead_time", "agent", "company", "market_segment",
                   "distribution_channel", "deposit_type", "customer_type"]
# Các định nghĩa rộng hơn dùng để kiểm tra độ nhạy (mỗi định nghĩa gộp các cụm của định nghĩa trước).
CLUSTER_VARIANTS = {
    "chính": CLUSTER_COLUMNS,
    "bỏ deposit_type": [c for c in CLUSTER_COLUMNS if c != "deposit_type"],
    "KS × ngày đến × lead time × phân khúc": ["hotel", "arrival_date", "lead_time", "market_segment"],
    "KS × ngày đến × lead time": ["hotel", "arrival_date", "lead_time"],
}
_OUTCOME_COLUMNS = {"is_canceled", "reservation_status", "reservation_status_date"}


def booking_cluster_id(df: pd.DataFrame, cols: list[str] | None = None) -> np.ndarray:
    """Mã cụm booking suy ra (int64) từ các cột đầu vào; NA được coi là một giá trị (dropna=False)."""
    cols = CLUSTER_COLUMNS if cols is None else list(cols)
    bad = _OUTCOME_COLUMNS.intersection(cols)
    if bad:
        raise ValueError(f"Không được dùng cột kết quả để định nghĩa cụm: {sorted(bad)}")
    return df.groupby(cols, dropna=False, sort=False, observed=True).ngroup().to_numpy(np.int64)


def direct_standardize(y, group, strata, ref_weights=None, row_weight=None,
                       n_groups: int | None = None, n_strata: int | None = None,
                       strata_rule: str = "common") -> dict:
    """Trung bình của y chuẩn hóa trực tiếp theo tầng cho từng nhóm.

    group, strata: mã số nguyên >= 0. ref_weights: trọng số chuẩn theo tầng (độ dài n_strata);
    mặc định là tổng row_weight theo tầng của mọi nhóm gộp lại. row_weight là số lần chọn mỗi dòng
    (bootstrap).

    strata_rule = "common" (mặc định, dùng để SO SÁNH các nhóm): chỉ dùng các tầng mà mọi nhóm có dữ
    liệu đều có mặt; mọi nhóm dùng cùng tập tầng và cùng trọng số chuẩn (chuẩn hóa lại trên tập đó),
    nên `coverage` (tỷ trọng chuẩn của tập tầng được dùng) giống nhau cho mọi nhóm.
    strata_rule = "own": mỗi nhóm dùng các tầng của riêng nó; các nhóm KHÔNG còn cùng cơ cấu chuẩn,
    chỉ dùng để mô tả từng nhóm, không dùng để so sánh.
    """
    y = np.asarray(y, float)
    g, s = np.asarray(group, np.int64), np.asarray(strata, np.int64)
    w = np.ones_like(y) if row_weight is None else np.asarray(row_weight, float)
    G = int(g.max()) + 1 if n_groups is None else n_groups
    K = int(s.max()) + 1 if n_strata is None else n_strata
    key = g * K + s
    W = np.bincount(key, weights=w, minlength=G * K).reshape(G, K)
    Y = np.bincount(key, weights=w * y, minlength=G * K).reshape(G, K)
    ref = W.sum(axis=0) if ref_weights is None else np.asarray(ref_weights, float)
    ref = ref / ref.sum()
    present = W > 0
    active = W.sum(axis=1) > 0
    if strata_rule == "common":
        shared = present[active].all(axis=0) if active.any() else np.zeros(K, bool)
        use = np.outer(active, shared)
    elif strata_rule == "own":
        use = present
    else:
        raise ValueError("strata_rule phải là 'common' hoặc 'own'")
    mean_gs = np.divide(Y, W, out=np.zeros_like(Y), where=present)
    cov = (use * ref).sum(axis=1)
    std = np.divide((use * ref * mean_gs).sum(axis=1), cov, out=np.full(G, np.nan), where=cov > 0)
    crude = np.divide(Y.sum(axis=1), W.sum(axis=1), out=np.full(G, np.nan), where=W.sum(axis=1) > 0)
    return {"std_mean": std, "coverage": cov, "crude_mean": crude, "strata_used": use}


def matched_cell_contrast(y, cell, group, block_of_cell, row_weight=None, weights: str = "pooled",
                          fixed_weights=None, n_cells: int | None = None, n_blocks: int | None = None) -> dict:
    """So hai nhóm (group 0 = tham chiếu, 1 = so sánh) trên các ô có cả hai nhóm, cùng trọng số ô.

    Với mỗi khối b (ví dụ khách sạn) và tập ô ghép cặp C_b (ô có cả hai nhóm):
        M_g = sum_{c in C_b} w_c * mean_{c,g} / sum_{c in C_b} w_c,   chênh (%) = (M_1 / M_0 - 1) * 100.
    weights: 'pooled' (w_c = W_c0 + W_c1), 'ref' (W_c0), 'comp' (W_c1), 'equal' (1) – ước lượng lại từ
    row_weight; hoặc fixed_weights (mảng theo ô, cố định từ mẫu gốc): khi đó ô mất ghép cặp trong một
    lần bootstrap bị bỏ và `kept_weight_share` là tỷ trọng trọng số cố định còn lại.
    Dòng có group khác 0/1 bị bỏ qua.
    """
    y = np.asarray(y, float)
    c, g = np.asarray(cell, np.int64), np.asarray(group, np.int64)
    w = np.ones_like(y) if row_weight is None else np.asarray(row_weight, float)
    keep = (g == 0) | (g == 1)
    c, g, y, w = c[keep], g[keep], y[keep], w[keep]
    bc = np.asarray(block_of_cell, np.int64)
    C = len(bc) if n_cells is None else n_cells
    B = int(bc.max()) + 1 if n_blocks is None else n_blocks
    W = np.bincount(c * 2 + g, weights=w, minlength=2 * C).reshape(C, 2)
    Y = np.bincount(c * 2 + g, weights=w * y, minlength=2 * C).reshape(C, 2)
    matched = (W[:, 0] > 0) & (W[:, 1] > 0)
    m = np.divide(Y, W, out=np.zeros_like(Y), where=W > 0)
    if fixed_weights is not None:
        base = np.asarray(fixed_weights, float)
    else:
        base = {"pooled": W.sum(axis=1), "ref": W[:, 0], "comp": W[:, 1], "equal": np.ones(C)}[weights]
    wc = np.where(matched, base, 0.0)
    den = np.bincount(bc, weights=wc, minlength=B)
    M0 = np.divide(np.bincount(bc, weights=wc * m[:, 0], minlength=B), den, out=np.full(B, np.nan), where=den > 0)
    M1 = np.divide(np.bincount(bc, weights=wc * m[:, 1], minlength=B), den, out=np.full(B, np.nan), where=den > 0)
    out = {"mean_ref": M0, "mean_comp": M1, "pct_diff": (M1 / M0 - 1) * 100,
           "n_matched_cells": np.bincount(bc, weights=matched.astype(float), minlength=B), "matched": matched}
    if fixed_weights is not None:
        tot = np.bincount(bc, weights=np.where(base > 0, base, 0.0), minlength=B)
        out["kept_weight_share"] = np.divide(den, tot, out=np.full(B, np.nan), where=tot > 0)
    return out


# Tỷ lệ
def wilson_ci(k, n, conf: float = 0.95):
    """Khoảng tin cậy Wilson cho tỷ lệ k/n (vector hóa)."""
    k, n = np.asarray(k, float), np.asarray(n, float)
    z = stats.norm.ppf(0.5 + conf / 2)
    p = k / n
    denom = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denom
    half = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / denom
    return centre - half, centre + half


# Q3 – phân rã shift-share
def shift_share(S1, Y1, S2, Y2, N1=None, N2=None, min_n: int = 1) -> dict:
    """Phân rã thay đổi trung bình thành phần trong ô, cơ cấu và ô không khớp.

    S = tổng trọng số, Y = tổng trọng số * giá trị, N = số dòng theo ô.
    Ô khớp có ít nhất min_n dòng ở mỗi giai đoạn; các ô khác vẫn góp vào tổng.
    L/P dùng trọng số giai đoạn 1/2; delta = within + composition + unmatched.
    """
    S1, Y1, S2, Y2 = (np.asarray(x, float) for x in (S1, Y1, S2, Y2))
    N1 = S1 if N1 is None else np.asarray(N1, float)
    N2 = S2 if N2 is None else np.asarray(N2, float)
    T1, T2 = S1.sum(), S2.sum()
    M1, M2 = Y1.sum() / T1, Y2.sum() / T2

    C = (S1 > 0) & (S2 > 0) & (N1 >= min_n) & (N2 >= min_n)
    out = {"M1": M1, "M2": M2, "delta": M2 - M1, "n_cells": int(((S1 > 0) | (S2 > 0)).sum()),
           "n_matched_cells": int(C.sum())}
    if not C.any():
        raise ValueError("Không có ô nào khớp giữa hai giai đoạn")
    m1, m2 = Y1[C] / S1[C], Y2[C] / S2[C]
    v1, v2 = S1[C] / S1[C].sum(), S2[C] / S2[C].sum()
    M1C, M2C = (v1 * m1).sum(), (v2 * m2).sum()
    W1E, W2N = 1 - S1[C].sum() / T1, 1 - S2[C].sum() / T2
    ME = Y1[~C].sum() / S1[~C].sum() if S1[~C].sum() > 0 else 0.0
    MN = Y2[~C].sum() / S2[~C].sum() if S2[~C].sum() > 0 else 0.0

    out.update({
        "M1_matched": M1C, "M2_matched": M2C,
        "within_L": (v1 * (m2 - m1)).sum(), "composition_L": ((v2 - v1) * m2).sum(),
        "within_P": (v2 * (m2 - m1)).sum(), "composition_P": ((v2 - v1) * m1).sum(),
        "unmatched": W2N * (MN - M2C) - W1E * (ME - M1C),
        "share_unmatched_P1": W1E, "share_unmatched_P2": W2N,
    })
    out["std_M2_L"] = (v1 * m2).sum()
    out["std_change_pct_L"] = out["within_L"] / M1C * 100
    out["std_change_pct_P"] = out["within_P"] / (v2 * m1).sum() * 100
    out["observed_change_pct"] = out["delta"] / M1 * 100
    out["identity_error_L"] = out["delta"] - (out["within_L"] + out["composition_L"] + out["unmatched"])
    out["identity_error_P"] = out["delta"] - (out["within_P"] + out["composition_P"] + out["unmatched"])
    return out


def cell_aggregates(cell_idx, period_idx, y, w=None, row_weight=None, n_cells=None):
    """Tổng S, Y, N theo ô và giai đoạn (0/1); row_weight là số lần chọn dòng khi bootstrap."""
    cell_idx, period_idx = np.asarray(cell_idx), np.asarray(period_idx)
    y = np.asarray(y, float)
    w = np.ones_like(y) if w is None else np.asarray(w, float)
    rw = np.ones_like(y) if row_weight is None else np.asarray(row_weight, float)
    K = int(cell_idx.max()) + 1 if n_cells is None else n_cells
    key = cell_idx * 2 + period_idx
    S = np.bincount(key, weights=rw * w, minlength=2 * K).reshape(K, 2)
    Y = np.bincount(key, weights=rw * w * y, minlength=2 * K).reshape(K, 2)
    N = np.bincount(key, weights=rw, minlength=2 * K).reshape(K, 2)
    return S, Y, N


def adr_decomposition(df: pd.DataFrame, value: str, period_col: str, periods: tuple,
                      cell_cols: list[str], weight_col: str | None = None, min_n: int = 1):
    """Trả về kết quả shift_share và bảng thống kê theo ô từ DataFrame."""
    assert df[period_col].isin(periods).all(), "Có dòng ngoài hai giai đoạn"
    cell = df.groupby(cell_cols, sort=True, observed=True).ngroup().to_numpy()
    period = (df[period_col] == periods[1]).astype(int).to_numpy()
    w = None if weight_col is None else df[weight_col].to_numpy()
    S, Y, N = cell_aggregates(cell, period, df[value].to_numpy(), w)
    res = shift_share(S[:, 0], Y[:, 0], S[:, 1], Y[:, 1], N[:, 0], N[:, 1], min_n=min_n)
    keys = df.groupby(cell_cols, sort=True, observed=True).size().reset_index()[cell_cols]
    table = keys.assign(n_P1=N[:, 0], n_P2=N[:, 1],
                        mean_P1=np.divide(Y[:, 0], S[:, 0], out=np.full(len(S), np.nan), where=S[:, 0] > 0),
                        mean_P2=np.divide(Y[:, 1], S[:, 1], out=np.full(len(S), np.nan), where=S[:, 1] > 0))
    return res, table


# Q4 – bảng 2x2 theo tầng, Mantel-Haenszel
def stratified_2x2(df: pd.DataFrame, strata_cols: list[str], group_col: str, exposed,
                   outcome_col: str) -> pd.DataFrame:
    """Bảng 2x2 mỗi tầng: a/b = có/không sự kiện ở exposed, c/d = nhóm còn lại."""
    e = df[group_col].eq(exposed)
    y = df[outcome_col].astype(bool)
    keys = [df[c] for c in strata_cols] if strata_cols else [pd.Series(0, index=df.index, name="all")]
    t = pd.DataFrame({"a": e & y, "b": e & ~y, "c": ~e & y, "d": ~e & ~y}).astype(int)
    out = t.groupby(keys, observed=True).sum()
    out["n"] = out[["a", "b", "c", "d"]].sum(axis=1)
    return out


def mantel_haenszel(a, b, c, d, conf: float = 0.95) -> dict:
    """OR = sum(a*d/n) / sum(b*c/n), CI theo Robins-Breslow-Greenland (1986).

    Tầng chỉ có một nhóm không đóng góp; trả NaN khi OR bằng 0 hoặc vô cực.
    """
    a, b, c, d = (np.asarray(x, float) for x in (a, b, c, d))
    n = a + b + c + d
    m = n > 0
    a, b, c, d, n = a[m], b[m], c[m], d[m], n[m]
    R, S = a * d / n, b * c / n
    P, Q = (a + d) / n, (b + c) / n
    sR, sS = R.sum(), S.sum()
    informative = ((a + b) > 0) & ((c + d) > 0)
    if sR == 0 or sS == 0:
        return {"or": np.nan, "ci_low": np.nan, "ci_high": np.nan, "se_log": np.nan,
                "n_strata": int(m.sum()), "n_informative_strata": int(informative.sum()),
                "rows_informative": float(n[informative].sum()), "rows_total": float(n.sum())}
    or_mh = sR / sS
    var = ((P * R).sum() / (2 * sR**2) + (P * S + Q * R).sum() / (2 * sR * sS)
           + (Q * S).sum() / (2 * sS**2))
    z = stats.norm.ppf(0.5 + conf / 2)
    se = np.sqrt(var)
    return {"or": or_mh, "ci_low": np.exp(np.log(or_mh) - z * se), "ci_high": np.exp(np.log(or_mh) + z * se),
            "se_log": se, "n_strata": int(m.sum()), "n_informative_strata": int(informative.sum()),
            "rows_informative": float(n[informative].sum()), "rows_total": float(n.sum())}


def mh_weight_share(a, b, c, d) -> np.ndarray:
    """Tỷ trọng từng tầng trong OR_MH, chuẩn hóa từ trọng số b*c/n."""
    a, b, c, d = (np.asarray(x, float) for x in (a, b, c, d))
    n = a + b + c + d
    w = np.divide(b * c, n, out=np.zeros_like(n), where=n > 0)
    return w / w.sum()


def cmh_test(a, b, c, d) -> dict:
    """Kiểm định Cochran-Mantel-Haenszel (không hiệu chỉnh liên tục), H0: OR = 1 trong mọi tầng."""
    a, b, c, d = (np.asarray(x, float) for x in (a, b, c, d))
    n = a + b + c + d
    m = n > 1
    a, b, c, d, n = a[m], b[m], c[m], d[m], n[m]
    n1, n0, m1, m0 = a + b, c + d, a + c, b + d
    E = n1 * m1 / n
    V = n1 * n0 * m1 * m0 / (n**2 * (n - 1))
    stat = (a - E).sum() ** 2 / V.sum()
    return {"stat": stat, "p_value": stats.chi2.sf(stat, 1)}


def standardized_rates(a, b, c, d) -> dict:
    """Chuẩn hóa tỷ lệ hai nhóm theo số dòng mỗi tầng; chỉ dùng tầng có cả hai nhóm."""
    a, b, c, d = (np.asarray(x, float) for x in (a, b, c, d))
    inf = ((a + b) > 0) & ((c + d) > 0)
    w = (a + b + c + d)[inf]
    p1 = a[inf] / (a + b)[inf]
    p0 = c[inf] / (c + d)[inf]
    r1, r0 = (w * p1).sum() / w.sum(), (w * p0).sum() / w.sum()
    return {"rate_exposed": r1, "rate_unexposed": r0, "rate_difference": r1 - r0, "rows_used": w.sum()}


def misclassify_events(a, b, c, d, q: float):
    """Giả định chuyển tỷ lệ q sự kiện từ a sang c; giữ b, d và tổng số dòng/sự kiện."""
    a = np.asarray(a, float)
    return a * (1 - q), np.asarray(b, float), np.asarray(c, float) + q * a, np.asarray(d, float)


def bisect_root(f, lo: float, hi: float, tol: float = 1e-6, max_iter: int = 200):
    """Tìm nghiệm của f trên [lo, hi] bằng chia đôi; trả về NaN nếu f không đổi dấu."""
    flo, fhi = f(lo), f(hi)
    if np.sign(flo) == np.sign(fhi):
        return np.nan
    for _ in range(max_iter):
        mid = (lo + hi) / 2
        fm = f(mid)
        if abs(hi - lo) < tol:
            break
        if np.sign(fm) == np.sign(flo):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


# Bootstrap phân tầng theo dòng hoặc theo cụm
def stratified_cluster_bootstrap(stat_fn, strata, clusters, n_boot: int = 2000, seed: int = 0) -> np.ndarray:
    """Rút có hoàn lại đúng số cụm của từng tầng; mỗi cụm phải nằm trọn trong một tầng.

    stat_fn nhận số lần xuất hiện của mỗi dòng. Dùng clusters = np.arange(n_rows)
    để bootstrap theo dòng.
    """
    strata, clusters = np.asarray(strata), np.asarray(clusters)
    uniq, cl_of_row = np.unique(clusters, return_inverse=True)
    K = len(uniq)
    cl_stratum = np.empty(K, dtype=strata.dtype)
    cl_stratum[cl_of_row] = strata
    assert (cl_stratum[cl_of_row] == strata).all(), "Có cụm nằm ở nhiều tầng"
    order = np.argsort(cl_stratum, kind="stable")
    s_sorted = cl_stratum[order]
    _, start, size = np.unique(s_sorted, return_index=True, return_counts=True)
    slot_start = np.repeat(start, size)  # Giới hạn lấy mẫu trong từng tầng.
    slot_size = np.repeat(size, size)
    rng = np.random.default_rng(seed)
    reps = []
    for _ in range(n_boot):
        pick = slot_start + np.floor(rng.random(K) * slot_size).astype(np.int64)
        counts = np.bincount(order[pick], minlength=K)
        reps.append(np.atleast_1d(stat_fn(counts[cl_of_row].astype(float))))
    return np.vstack(reps)


def percentile_ci(reps, conf: float = 0.95, axis: int = 0):
    alpha = (1 - conf) / 2 * 100
    return np.nanpercentile(reps, alpha, axis=axis), np.nanpercentile(reps, 100 - alpha, axis=axis)
