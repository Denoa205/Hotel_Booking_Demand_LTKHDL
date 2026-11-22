"""Tiền xử lý dữ liệu Hotel Booking Demand.

Giữ nguyên số dòng và giá trị gốc; chỉ đổi kiểu, thêm biến dẫn xuất và cờ chất lượng.
Không điền giá trị thiếu. Các quyết định tiền xử lý được giải thích trong notebook.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

# Hằng số
RAW_FILENAME = "hotel_bookings.csv"
RAW_MD5 = "5bf588c5a949443e021fb7c847d31b27"
RAW_SHAPE = (119_390, 32)
RAW_COLUMNS = [
    "hotel", "is_canceled", "lead_time", "arrival_date_year", "arrival_date_month",
    "arrival_date_week_number", "arrival_date_day_of_month", "stays_in_weekend_nights",
    "stays_in_week_nights", "adults", "children", "babies", "meal", "country",
    "market_segment", "distribution_channel", "is_repeated_guest", "previous_cancellations",
    "previous_bookings_not_canceled", "reserved_room_type", "assigned_room_type",
    "booking_changes", "deposit_type", "agent", "company", "days_in_waiting_list",
    "customer_type", "adr", "required_car_parking_spaces", "total_of_special_requests",
    "reservation_status", "reservation_status_date",
]

PROCESSED_FILENAME = "hotel_bookings_processed.csv"
DICTIONARY_FILENAME = "data_dictionary.csv"

MONTH_ORDER = [
    "January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December",
]
MONTH_TO_NUM = {m: i for i, m in enumerate(MONTH_ORDER, start=1)}

LEAD_BINS = [-1, 7, 30, 90, 180, 365, np.inf]
LEAD_LABELS = ["0-7", "8-30", "31-90", "91-180", "181-365", ">365"]

ADR_EXTREME_THRESHOLD = 1_000
LARGE_PARTY_ADULTS = 4
IQR_K = 1.5

MISSING_FLAGS = ["children_missing", "country_missing"]
# agent/company: NULL nghĩa là "không áp dụng" (Antonio et al., 2019, Table 1).
NULL_FLAGS = ["agent_is_null", "company_is_null"]
ANOMALY_FLAGS = [
    "flag_adr_negative",
    "flag_adr_extreme",
    "flag_adr_iqr_outlier_hotel",
    "flag_adr_zero_non_complementary",
    "flag_zero_guests",
    "flag_kids_no_adult",
    "flag_zero_nights",
    "flag_large_party",
    "flag_checkout_date_mismatch",
    "flag_country_code_nonstandard",
    "flag_undefined_segment_or_channel",
]

# Các cột gây rò rỉ khi dự đoán hủy tại thời điểm đặt phòng.
LEAKAGE_COLUMNS = ["reservation_status", "reservation_status_date", "booking_changes"]
OUTCOME_COLUMNS = ["is_canceled", "reservation_status", "reservation_status_date"]
# Biến dẫn xuất dùng cột kết quả hoặc phụ thuộc vào các dòng khác.
OUTCOME_DEPENDENT_COLUMNS = ["flag_checkout_date_mismatch", "is_exact_duplicate",
                             "dup_group_id", "dup_group_size"]
DATASET_LEVEL_COLUMNS = ["flag_adr_iqr_outlier_hotel", "is_exact_duplicate",
                         "dup_group_id", "dup_group_size"]

# Nhật ký kiểm tra
@dataclass
class AuditLog:
    """Nhật ký số dòng/cột, lý do và kiểm tra của từng bước."""

    records: list = field(default_factory=list)

    def record(self, step: str, before: pd.DataFrame, after: pd.DataFrame,
               reason: str, check: str) -> None:
        self.records.append({
            "step": step,
            "rows_before": len(before),
            "rows_after": len(after),
            "rows_removed": len(before) - len(after),
            "cols_before": before.shape[1],
            "cols_after": after.shape[1],
            "reason": reason,
            "check": check,
        })

    def to_frame(self) -> pd.DataFrame:
        return pd.DataFrame(self.records)


def file_md5(path: str | Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# P0. Đọc dữ liệu gốc
def load_raw(path: str | Path, verify: bool = True) -> pd.DataFrame:
    """Đọc CSV gốc (chỉ đọc) và kiểm tra MD5, kích thước, tên cột."""
    path = Path(path)
    if verify:
        md5 = file_md5(path)
        assert md5 == RAW_MD5, f"MD5 không khớp: {md5} (mong đợi {RAW_MD5})"
    df = pd.read_csv(path)
    if verify:
        assert df.shape == RAW_SHAPE, f"Kích thước bất thường: {df.shape}"
        assert list(df.columns) == RAW_COLUMNS, "Tên/thứ tự cột khác bản gốc"
    return df


# P1. Đổi kiểu dữ liệu (không mất thông tin)
def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo ngày đến; đổi kiểu ngày, số trẻ em và mã đại lý/công ty không mất dữ liệu."""
    out = df.copy()

    assert out["arrival_date_month"].isin(MONTH_TO_NUM).all(), "Có tên tháng không hợp lệ"
    for col in ["children", "agent", "company"]:
        vals = out[col].dropna()
        assert (vals % 1 == 0).all(), f"{col} có phần thập phân, không đổi sang số nguyên được"

    out["arrival_date"] = pd.to_datetime(
        {"year": out["arrival_date_year"],
         "month": out["arrival_date_month"].map(MONTH_TO_NUM),
         "day": out["arrival_date_day_of_month"]},
        errors="coerce",
    )
    out["reservation_status_date"] = pd.to_datetime(
        out["reservation_status_date"], format="%Y-%m-%d", errors="coerce")
    out["children"] = out["children"].astype("Int64")
    for col in ["agent", "company"]:
        out[col] = out[col].astype("Int64").astype("string")

    assert out["arrival_date"].notna().all(), "Có ngày đến không hợp lệ (NaT)"
    assert out["reservation_status_date"].notna().all(), "Có ngày trạng thái không hợp lệ"
    for col in ["children", "agent", "company"]:
        assert out[col].isna().sum() == df[col].isna().sum()
    return out


# P2. Cờ giá trị thiếu (không điền)
def add_missing_flags(df: pd.DataFrame) -> pd.DataFrame:
    """Gắn cờ thiếu (children/country) và không áp dụng (agent/company); giữ nguyên NA."""
    out = df.copy()
    out["children_missing"] = out["children"].isna()
    out["country_missing"] = out["country"].isna()
    out["agent_is_null"] = out["agent"].isna()
    out["company_is_null"] = out["company"].isna()
    return _as_plain_bool(out, MISSING_FLAGS + NULL_FLAGS)


# P3 + P5. Nhãn chuẩn hóa và biến dẫn xuất (cột mới, không sửa cột gốc)
def add_derived_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    # Undefined và SC cùng nghĩa "không kèm bữa ăn" (Antonio et al., 2019).
    out["meal_clean"] = out["meal"].replace({"Undefined": "SC"})

    out["total_nights"] = out["stays_in_weekend_nights"] + out["stays_in_week_nights"]
    out["total_guests"] = (out["adults"] + out["children"] + out["babies"]).astype("Int64")

    out["arrival_month_num"] = out["arrival_date"].dt.month.astype("int64")
    out["arrival_month_start"] = out["arrival_date"].dt.to_period("M").dt.to_timestamp()
    # Ngày đặt phòng suy ra; chỉ đúng nếu lead_time được tính đến ngày đến dự kiến
    out["booking_date"] = out["arrival_date"] - pd.to_timedelta(out["lead_time"], unit="D")
    out["lead_time_bin"] = pd.cut(out["lead_time"], bins=LEAD_BINS, labels=LEAD_LABELS)

    out["country_group"] = np.select(
        [out["country"].isna(), out["country"].eq("PRT")],
        ["Unknown", "PRT"], default="Foreign")
    out["room_changed"] = out["reserved_room_type"] != out["assigned_room_type"]
    return _as_plain_bool(out, ["room_changed"])


# P4. Cờ chất lượng (không xóa)
def _adr_iqr_upper_fence_by_hotel(df: pd.DataFrame, k: float = IQR_K) -> pd.Series:
    """Ngưỡng trên IQR của adr tính riêng cho từng khách sạn (trên toàn bộ dòng)."""
    q = df.groupby("hotel")["adr"].quantile([0.25, 0.75]).unstack()
    fence = q[0.75] + k * (q[0.75] - q[0.25])
    return df["hotel"].map(fence)


def add_quality_flags(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    adr = out["adr"]
    out["flag_adr_negative"] = adr < 0
    out["flag_adr_extreme"] = adr > ADR_EXTREME_THRESHOLD
    out["flag_adr_iqr_outlier_hotel"] = adr > _adr_iqr_upper_fence_by_hotel(out)
    out["flag_adr_zero_non_complementary"] = (adr == 0) & (out["market_segment"] != "Complementary")

    n_kids = out["children"].fillna(0) + out["babies"]   # chỉ để gắn cờ, không ghi vào dữ liệu
    out["flag_zero_guests"] = (out["adults"] == 0) & (n_kids == 0) & out["children"].notna()
    out["flag_kids_no_adult"] = (out["adults"] == 0) & (n_kids > 0)
    out["flag_zero_nights"] = out["total_nights"] == 0
    out["flag_large_party"] = out["adults"] > LARGE_PARTY_ADULTS

    expected_checkout = out["arrival_date"] + pd.to_timedelta(out["total_nights"], unit="D")
    out["flag_checkout_date_mismatch"] = (
        (out["reservation_status"] == "Check-Out")
        & (out["reservation_status_date"] != expected_checkout))
    out["flag_country_code_nonstandard"] = out["country"].notna() & (out["country"].str.len() != 3)
    out["flag_undefined_segment_or_channel"] = (
        out["market_segment"].eq("Undefined") | out["distribution_channel"].eq("Undefined"))
    return _as_plain_bool(out, ANOMALY_FLAGS)


def _as_plain_bool(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    """Ép cờ sang bool; báo lỗi nếu còn NA."""
    for c in cols:
        assert df[c].notna().all(), f"Cờ {c} có NA"
        df[c] = df[c].astype(bool)
    return df


def add_duplicate_info(df: pd.DataFrame) -> pd.DataFrame:
    """Gắn cờ trùng từ lần thứ hai trên 32 cột gốc, thêm mã nhóm và kích thước nhóm.

    Giữ mọi dòng; mã nhóm dùng cho bootstrap theo cụm.
    """
    out = df.copy()
    out["is_exact_duplicate"] = out.duplicated(subset=RAW_COLUMNS, keep="first")
    out["dup_group_id"] = out.groupby(RAW_COLUMNS, dropna=False, sort=False).ngroup().astype("int64")
    out["dup_group_size"] = out.groupby("dup_group_id")["dup_group_id"].transform("size").astype("int64")
    return out


# Kiểm tra chồng lấn giữa các cờ
def flag_overlap(df: pd.DataFrame, flags: list[str] | None = None) -> pd.DataFrame:
    """Ma trận số dòng thỏa đồng thời từng cặp cờ (đường chéo = số dòng của cờ)."""
    flags = flags or ANOMALY_FLAGS
    m = df[flags].astype("int64")
    return m.T @ m


def flag_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Số dòng, tỷ lệ, tỷ lệ hủy (và tỷ lệ dòng trùng nếu đã có cột trùng) của từng cờ."""
    has_dup = "is_exact_duplicate" in df.columns
    flags = [f for f in MISSING_FLAGS + NULL_FLAGS + ANOMALY_FLAGS if f in df.columns]
    rows = []
    for f in flags + (["is_exact_duplicate"] if has_dup else []):
        mask = df[f].astype(bool)
        row = {
            "flag": f,
            "n_rows": int(mask.sum()),
            "pct_rows": round(mask.mean() * 100, 3),
            "cancel_rate_pct": round(df.loc[mask, "is_canceled"].mean() * 100, 1) if mask.any() else np.nan,
        }
        if has_dup:
            row["pct_also_exact_duplicate"] = (round(df.loc[mask, "is_exact_duplicate"].mean() * 100, 1)
                                               if mask.any() and f != "is_exact_duplicate" else np.nan)
        rows.append(row)
    return pd.DataFrame(rows)


# Từ điển dữ liệu
# "yes": thuộc tính có từ lúc đặt, nhưng giá trị có thể đã được sửa trước ngày đến.
# Nguồn: Antonio et al. (2019), mốc lấy giá trị "day prior to arrival date".
COLUMN_META: dict[str, tuple[str, str, str]] = {
    "hotel": ("raw", "yes", "Loại khách sạn: City Hotel hoặc Resort Hotel."),
    "is_canceled": ("target", "target", "1 = Canceled hoặc No-Show, 0 = Check-Out."),
    "lead_time": ("raw", "yes", "Số ngày từ lúc đặt đến ngày đến dự kiến."),
    "arrival_date_year": ("raw", "yes", "Năm đến dự kiến."),
    "arrival_date_month": ("raw", "yes", "Tháng đến dự kiến (tên tiếng Anh)."),
    "arrival_date_week_number": ("raw", "yes", "Số tuần trong dữ liệu gốc; KHÔNG khớp tuần ISO, nên dùng arrival_date."),
    "arrival_date_day_of_month": ("raw", "yes", "Ngày trong tháng của ngày đến."),
    "stays_in_weekend_nights": ("raw", "yes", "Số đêm thứ Bảy/Chủ nhật."),
    "stays_in_week_nights": ("raw", "yes", "Số đêm thứ Hai-thứ Sáu."),
    "adults": ("raw", "yes", "Số người lớn."),
    "children": ("raw_converted", "yes", "Số trẻ em; Int64, giữ 4 giá trị NA (xem children_missing)."),
    "babies": ("raw", "yes", "Số em bé."),
    "meal": ("raw", "yes", "Gói ăn gốc (BB, HB, FB, SC, Undefined)."),
    "country": ("raw", "uncertain", "Mã quốc gia gốc (ISO 3166-1 alpha-3), giữ NA = thiếu thật; có mã 2 ký tự 'CN'. Chưa xác minh thời điểm ghi nhận."),
    "market_segment": ("raw", "yes", "Phân khúc thị trường."),
    "distribution_channel": ("raw", "yes", "Kênh phân phối."),
    "is_repeated_guest": ("raw", "yes", "1 = khách có lịch sử đặt trước đó."),
    "previous_cancellations": ("raw", "yes", "Số booking trước đó đã hủy."),
    "previous_bookings_not_canceled": ("raw", "yes", "Số booking trước đó không hủy."),
    "reserved_room_type": ("raw", "yes", "Mã loại phòng đã đặt."),
    "assigned_room_type": ("raw", "uncertain", "Mã loại phòng được xếp; giá trị ở mốc trước ngày đến một ngày, có thể khác phòng đã đặt do vận hành."),
    "booking_changes": ("raw", "no", "Số thay đổi từ lúc tạo booking 'until the moment of check-in or cancellation' (Antonio et al., 2019) – rò rỉ."),
    "deposit_type": ("raw", "uncertain", "Loại đặt cọc; tính từ các khoản thanh toán 'before the booking's arrival or cancellation date' (Antonio et al., 2019)."),
    "agent": ("raw_converted", "yes", "Mã đại lý (chuỗi). NA = nhãn 'NULL' gốc, theo tác giả là 'không áp dụng' (booking không đến từ đại lý); 3.167 booking kênh TA/TO có NULL – không nhất quán, chưa giải thích được."),
    "company": ("raw_converted", "yes", "Mã công ty (chuỗi). NA = nhãn 'NULL' gốc, theo tác giả là 'không áp dụng'."),
    "days_in_waiting_list": ("raw", "uncertain", "Số ngày trong danh sách chờ trước khi được xác nhận."),
    "customer_type": ("raw", "yes", "Loại khách."),
    "adr": ("raw", "uncertain", "Average Daily Rate (đơn vị tiền tệ gốc/đêm); không phải doanh thu thực thu."),
    "required_car_parking_spaces": ("raw", "uncertain", "Số chỗ đỗ xe yêu cầu."),
    "total_of_special_requests": ("raw", "uncertain", "Số yêu cầu đặc biệt."),
    "reservation_status": ("raw", "no", "Trạng thái cuối; suy ra trực tiếp is_canceled (rò rỉ)."),
    "reservation_status_date": ("raw_converted", "no", "Ngày ghi nhận trạng thái cuối (datetime; rò rỉ)."),
    # Dẫn xuất
    "arrival_date": ("derived", "yes", "Ngày đến dự kiến ghép từ năm-tháng-ngày."),
    "meal_clean": ("derived", "yes", "meal sau khi gộp Undefined vào SC."),
    "total_nights": ("derived", "yes", "stays_in_weekend_nights + stays_in_week_nights."),
    "total_guests": ("derived", "yes", "adults + children + babies; NA nếu children NA."),
    "arrival_month_num": ("derived", "yes", "Tháng đến dạng số 1-12."),
    "arrival_month_start": ("derived", "yes", "Ngày đầu tháng của ngày đến (trục thời gian theo tháng)."),
    "booking_date": ("derived", "yes", "Ngày đặt suy ra = arrival_date - lead_time."),
    "lead_time_bin": ("derived", "yes", "Khoảng lead_time: 0-7, 8-30, 31-90, 91-180, 181-365, >365 ngày."),
    "country_group": ("derived", "uncertain", "PRT / Foreign / Unknown (Unknown = country thiếu)."),
    "room_changed": ("derived", "uncertain", "True nếu assigned_room_type khác reserved_room_type."),
    # Cờ thiếu thật / cờ NULL (không áp dụng)
    "children_missing": ("missing_flag", "yes", "True nếu children thiếu (nguồn gốc 4 ô thiếu chưa xác định)."),
    "country_missing": ("missing_flag", "uncertain", "True nếu country trống; bài báo gốc không đếm ô trống như một nhãn (bằng chứng gián tiếp) nên xử lý như thiếu."),
    "agent_is_null": ("null_flag", "yes", "True nếu agent = 'NULL' gốc (không áp dụng theo tác giả)."),
    "company_is_null": ("null_flag", "yes", "True nếu company = 'NULL' gốc (không áp dụng theo tác giả)."),
    # Cờ chất lượng
    "flag_adr_negative": ("quality_flag", "n/a", "adr < 0."),
    "flag_adr_extreme": ("quality_flag", "n/a", f"adr > {ADR_EXTREME_THRESHOLD}."),
    "flag_adr_iqr_outlier_hotel": ("quality_flag", "n/a", "adr > Q3 + 1,5 x IQR, tính riêng từng khách sạn trên toàn bộ dữ liệu (phụ thuộc tập dữ liệu)."),
    "flag_adr_zero_non_complementary": ("quality_flag", "n/a", "adr = 0 và market_segment khác Complementary."),
    "flag_zero_guests": ("quality_flag", "n/a", "adults = children = babies = 0."),
    "flag_kids_no_adult": ("quality_flag", "n/a", "adults = 0 nhưng có trẻ em/em bé."),
    "flag_zero_nights": ("quality_flag", "n/a", "total_nights = 0."),
    "flag_large_party": ("quality_flag", "n/a", f"adults > {LARGE_PARTY_ADULTS}."),
    "flag_checkout_date_mismatch": ("quality_flag", "n/a", "Check-Out nhưng reservation_status_date khác arrival_date + total_nights (dùng cột kết quả)."),
    "flag_country_code_nonstandard": ("quality_flag", "n/a", "Mã quốc gia không đủ 3 ký tự (CN)."),
    "flag_undefined_segment_or_channel": ("quality_flag", "n/a", "market_segment hoặc distribution_channel = Undefined."),
    # Dòng trùng
    "is_exact_duplicate": ("duplicate_info", "n/a", "True từ lần xuất hiện thứ hai của dòng giống hệt trên 32 cột gốc (gồm cả cột kết quả)."),
    "dup_group_id": ("duplicate_info", "n/a", "Mã nhóm các dòng giống hệt nhau; số thứ tự tùy ý, chỉ có nghĩa trong cùng một lần chạy."),
    "dup_group_size": ("duplicate_info", "n/a", "Số dòng trong nhóm giống hệt (1 = duy nhất)."),
}

CATEGORICAL_LEAD = pd.CategoricalDtype(LEAD_LABELS, ordered=True)
BOOL_COLS = MISSING_FLAGS + NULL_FLAGS + ANOMALY_FLAGS + ["room_changed", "is_exact_duplicate"]
DATE_COLS = ["arrival_date", "reservation_status_date", "arrival_month_start", "booking_date"]
DTYPES_ON_LOAD = {
    "children": "Int64", "total_guests": "Int64",
    "agent": "string", "company": "string",
    **{c: "bool" for c in BOOL_COLS},
}


def build_data_dictionary(df: pd.DataFrame) -> pd.DataFrame:
    missing = set(df.columns) - set(COLUMN_META)
    assert not missing, f"Cột chưa có mô tả: {missing}"
    rows = []
    for col in df.columns:
        role, avail, desc = COLUMN_META[col]
        rows.append({
            "column": col, "dtype": str(df[col].dtype), "role": role,
            "available_at_booking": avail,
            "uses_outcome": col in OUTCOME_COLUMNS + OUTCOME_DEPENDENT_COLUMNS,
            "dataset_level": col in DATASET_LEVEL_COLUMNS,
            "n_missing": int(df[col].isna().sum()),
            "n_unique": int(df[col].nunique(dropna=True)), "description": desc,
        })
    return pd.DataFrame(rows)


# Toàn bộ quy trình
def run_pipeline(raw_path: str | Path) -> tuple[pd.DataFrame, AuditLog]:
    log = AuditLog()
    raw = load_raw(raw_path)
    log.record("P0 load_raw", raw, raw, "Đọc file gốc (chỉ đọc)",
               f"MD5={RAW_MD5}; shape={raw.shape}")

    df = convert_types(raw)
    log.record("P1 convert_types", raw, df, "Đổi kiểu không mất thông tin; thêm arrival_date",
               "0 NaT; số NA của children/agent/company không đổi")

    prev, df = df, add_missing_flags(df)
    log.record("P2 add_missing_flags", prev, df, "Gắn cờ thiếu, không điền giá trị",
               "NA ở cột gốc giữ nguyên")

    prev, df = df, add_derived_features(df)
    log.record("P3+P5 add_derived_features", prev, df, "Nhãn chuẩn hóa và biến dẫn xuất ở cột mới",
               "Cột gốc không đổi")

    prev, df = df, add_quality_flags(df)
    log.record("P4 add_quality_flags", prev, df, "Gắn cờ bất thường, không xóa dòng",
               "Số dòng không đổi")

    prev, df = df, add_duplicate_info(df)
    log.record("P4 add_duplicate_info", prev, df, "Đánh dấu dòng trùng, không xóa",
               f"is_exact_duplicate={int(df['is_exact_duplicate'].sum())}")

    assert len(df) == RAW_SHAPE[0], "Số dòng thay đổi ngoài dự kiến"
    return df, log


def save_processed(df: pd.DataFrame, out_dir: str | Path) -> dict[str, Path]:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = {"data": out_dir / PROCESSED_FILENAME, "dictionary": out_dir / DICTIONARY_FILENAME}
    df.to_csv(paths["data"], index=False, date_format="%Y-%m-%d")
    build_data_dictionary(df).to_csv(paths["dictionary"], index=False, encoding="utf-8-sig")
    return paths


def load_processed(path: str | Path) -> pd.DataFrame:
    """Đọc CSV đã xử lý và khôi phục kiểu dữ liệu."""
    df = pd.read_csv(path, dtype=DTYPES_ON_LOAD, parse_dates=DATE_COLS)
    df["lead_time_bin"] = df["lead_time_bin"].astype(CATEGORICAL_LEAD)
    return df


# Tiện ích cho các notebook phân tích: lọc có báo số dòng
def filter_with_report(df: pd.DataFrame, mask: pd.Series, label: str) -> pd.DataFrame:
    """Lọc dữ liệu và in số dòng trước/sau."""
    out = df.loc[mask].copy()
    print(f"[{label}] {len(df):,} -> {len(out):,} dòng (loại {len(df) - len(out):,})")
    return out
