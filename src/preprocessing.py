"""Các hàm tiền xử lý dùng ở notebook 02 (mục 2) và hàm đọc lại dữ liệu processed."""

import pandas as pd


MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
          'August', 'September', 'October', 'November', 'December']
MONTH_NUMBER = {name: i for i, name in enumerate(MONTHS, start=1)}

# 32 cột của file gốc data/raw/hotel_bookings.csv, đúng thứ tự trong file
RAW_COLUMNS = [
    'hotel', 'is_canceled', 'lead_time', 'arrival_date_year', 'arrival_date_month',
    'arrival_date_week_number', 'arrival_date_day_of_month', 'stays_in_weekend_nights',
    'stays_in_week_nights', 'adults', 'children', 'babies', 'meal', 'country',
    'market_segment', 'distribution_channel', 'is_repeated_guest', 'previous_cancellations',
    'previous_bookings_not_canceled', 'reserved_room_type', 'assigned_room_type',
    'booking_changes', 'deposit_type', 'agent', 'company', 'days_in_waiting_list',
    'customer_type', 'adr', 'required_car_parking_spaces', 'total_of_special_requests',
    'reservation_status', 'reservation_status_date',
]

# CSV không lưu kiểu dữ liệu: các cột dưới đây phải được khai báo lại khi đọc file processed
PROCESSED_DTYPES = {'children': 'Int64', 'total_guests': 'Int64',
                    'agent': str, 'company': str}          # agent, company là mã phân loại
PROCESSED_DATE_COLUMNS = ['arrival_date', 'reservation_status_date_dt']


def load_processed(path):
    """Đọc file processed và khôi phục kiểu Int64, mã chuỗi và kiểu ngày tháng."""
    return pd.read_csv(path, dtype=PROCESSED_DTYPES, parse_dates=PROCESSED_DATE_COLUMNS,
                       date_format='%Y-%m-%d')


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
