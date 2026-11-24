"""Các hàm tiền xử lý được gọi riêng trong từng câu hỏi của notebook 02."""

import pandas as pd


MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
          'August', 'September', 'October', 'November', 'December']
MONTH_NUMBER = {name: i for i, name in enumerate(MONTHS, start=1)}


def report_rows(step, before, after):
    """In số dòng trước/sau một bước lọc và tỷ lệ bị loại."""
    removed = before - after
    share = removed / before if before else 0
    print(f'{step}: {before:,} → {after:,} dòng (loại {removed:,} dòng; {share:.1%})')


def add_arrival_date(data):
    """Trả về bản sao của data có thêm cột arrival_date (ngày nhận phòng dự kiến)."""
    out = data.copy()
    parts = pd.DataFrame({'year': out['arrival_date_year'],
                          'month': out['arrival_date_month'].map(MONTH_NUMBER),
                          'day': out['arrival_date_day_of_month']})
    out['arrival_date'] = pd.to_datetime(parts, errors='coerce')
    return out


def add_cluster_id(data, raw_columns):
    """Trả về bản sao có cột cluster_id: các dòng giống hệt ở 32 cột gốc có cùng mã."""
    out = data.copy()
    out['cluster_id'] = out.groupby(raw_columns, dropna=False).ngroup()
    return out
