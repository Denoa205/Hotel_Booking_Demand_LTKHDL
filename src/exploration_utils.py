"""Bảng tóm tắt và biểu đồ khám phá Hotel Booking Demand.

Các hàm nhận DataFrame hoặc Series từ notebook; không tự đọc/ghi file và không
thay đổi dữ liệu đầu vào. Hàm ``plot_*`` hiển thị hình bằng Matplotlib, còn hàm
``summarize_*`` và ``find_*`` trả về bảng để notebook lựa chọn cách hiển thị.
Các ngưỡng IQR/z-score và quyết định chọn dữ liệu vẫn nằm trong notebook 01.
"""

import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np
import pandas as pd
import seaborn as sns


def plot_numeric_distributions(numeric_data):
    """Vẽ lead time, ADR toàn miền/vùng 0–300, số đêm và yêu cầu đặc biệt."""
    def add_mean_median(ax, values):
        ax.axvline(values.mean(), color='#c0392b', linestyle='--', lw=1.4, label='Mean toàn bộ')
        ax.axvline(values.median(), color='#2e7d32', linestyle='--', lw=1.4, label='Median toàn bộ')
        ax.legend(fontsize=8)


    fig = plt.figure(figsize=(16, 9))
    grid = fig.add_gridspec(2, 3)
    ax_lead = fig.add_subplot(grid[0, 0])
    ax_adr_full = fig.add_subplot(grid[0, 1])
    ax_adr_zoom = fig.add_subplot(grid[0, 2])
    ax_nights = fig.add_subplot(grid[1, :2])
    ax_requests = fig.add_subplot(grid[1, 2])

    lead = numeric_data['lead_time'].dropna()
    ax_lead.hist(lead, bins=40, color='#5b8db8', edgecolor='white')
    add_mean_median(ax_lead, lead)
    ax_lead.set(title='Thời gian đặt trước', xlabel='lead_time (ngày)', ylabel='Số booking')

    adr = numeric_data['adr'].dropna()
    ax_adr_full.hist(adr, bins=60, color='#5b8db8', edgecolor='white')
    add_mean_median(ax_adr_full, adr)
    ax_adr_full.set(title='ADR: toàn bộ miền giá trị', xlabel='ADR (đơn vị tiền/đêm)',
                    ylabel='Số booking')

    adr_view = adr[adr.between(0, 300)]
    ax_adr_zoom.hist(adr_view, bins=np.arange(0, 301, 10), color='#5b8db8', edgecolor='white')
    add_mean_median(ax_adr_zoom, adr)
    ax_adr_zoom.set(title='ADR: vùng nhìn gần 0–300', xlabel='ADR (đơn vị tiền/đêm)',
                    ylabel='Số booking', xlim=(0, 300))

    week = numeric_data['stays_in_week_nights'].dropna()
    weekend = numeric_data['stays_in_weekend_nights'].dropna()
    levels = list(range(8))
    labels = [str(value) for value in levels] + ['8+']
    week_pct = [week.eq(value).mean() * 100 for value in levels] + [week.ge(8).mean() * 100]
    weekend_pct = [weekend.eq(value).mean() * 100 for value in levels] + [weekend.ge(8).mean() * 100]
    x = np.arange(len(labels))
    ax_nights.bar(x - 0.19, week_pct, width=0.38, color='#5b8db8', label='Đêm trong tuần')
    ax_nights.bar(x + 0.19, weekend_pct, width=0.38, color='#f4a261', label='Đêm cuối tuần')
    ax_nights.set_xticks(x, labels)
    ax_nights.set(title='Số đêm lưu trú', xlabel='Số đêm', ylabel='Tỷ lệ booking (%)')
    ax_nights.legend()

    requests = numeric_data['total_of_special_requests'].dropna()
    counts = requests.value_counts().sort_index()
    ax_requests.bar(counts.index, counts.values, color='#5b8db8', edgecolor='white')
    add_mean_median(ax_requests, requests)
    ax_requests.set_xticks(counts.index)
    ax_requests.set(title='Số yêu cầu đặc biệt', xlabel='Số yêu cầu', ylabel='Số booking')

    fig.suptitle('Phân phối các biến định lượng tiêu biểu', fontsize=15, fontweight='bold')
    fig.text(0.5, 0.015,
             f'Vùng ADR 0–300 hiển thị {len(adr_view):,}/{len(adr):,} booking; '
             f'{len(adr) - len(adr_view):,} booking ngoài vùng vẫn được giữ trong dữ liệu.' + chr(10) +
             'Đường mean và median được tính từ toàn bộ giá trị không thiếu của từng biến.',
             ha='center', fontsize=9)
    plt.tight_layout(rect=(0, 0.07, 1, 0.96))
    plt.show()


def plot_boxplots(numeric_data, columns):
    """Đặt boxplot có/ẩn điểm ngoại lai cạnh nhau cho các cột đã chọn."""
    fig, axes = plt.subplots(2, len(columns), figsize=(4 * len(columns), 8), squeeze=False)
    for i, col in enumerate(columns):
        # Hàng trên: vẽ cả điểm ngoại lai
        sns.boxplot(y=numeric_data[col], ax=axes[0, i], color='#5b8db8', flierprops={'markersize': 3})
        axes[0, i].set(title=col, ylabel='')
        # Hàng dưới: ẩn điểm ngoại lai để nhìn rõ phần hộp
        sns.boxplot(y=numeric_data[col], ax=axes[1, i], color='#5b8db8', showfliers=False)
        axes[1, i].set(title=col, ylabel='')

    plt.suptitle('Boxplot of Selected Numerical Variables', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()


def plot_cancellation_timing(cancel_days):
    """Vẽ số ngày hủy trước ngày đến với độ rộng cột 7 ngày và trung vị."""
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.hist(cancel_days, bins=range(0, cancel_days.max() + 8, 7),
            color='#5b8db8', edgecolor='white')
    ax.axvline(cancel_days.median(), color='green', ls='--',
               label=f'Median = {cancel_days.median():.0f} ngày')
    ax.set(title='Số ngày từ lúc hủy đến ngày đến dự kiến (booking Canceled)',
           xlabel='Số ngày hủy trước ngày đến (mỗi cột = 7 ngày)', ylabel='Số booking')
    ax.legend()
    plt.tight_layout()
    plt.show()


def plot_category_distributions(data, columns, month_order):
    """Vẽ tỷ lệ các nhóm; riêng tháng đến được sắp theo thứ tự lịch."""
    n_rows = (len(columns) + 2) // 3
    fig, axes = plt.subplots(n_rows, 3, figsize=(17, n_rows * 13 / 3), squeeze=False)
    for ax, col in zip(axes.flat, columns):
        shares = data[col].value_counts(normalize=True).mul(100)
        if col == 'arrival_date_month':
            shares = shares.reindex(month_order)          # xếp theo lịch thay vì theo tần suất
        sns.barplot(x=shares.values, y=shares.index.astype(str), color='#5b8db8', ax=ax)
        for i, v in enumerate(shares.values):
            ax.text(v + 0.5, i, f'{v:.1f}%', va='center', fontsize=8)
        ax.set(title=col, xlabel='% booking', ylabel='', xlim=(0, shares.max() * 1.25))

    for ax in axes.flat[len(columns):]:
        ax.set_visible(False)
    plt.suptitle('Phân phối các biến phân loại chính', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()


def plot_correlation_heatmap(correlations):
    """Vẽ nửa dưới ma trận tương quan đã được tính trong notebook."""
    mask_upper = np.triu(np.ones_like(correlations, dtype=bool))   # chỉ vẽ nửa dưới, tránh lặp
    fig, ax = plt.subplots(figsize=(12, 9))
    sns.heatmap(correlations, mask=mask_upper, cmap='RdBu_r', center=0, vmin=-1, vmax=1,
                annot=True, fmt='.2f', annot_kws={'size': 8}, linewidths=0.5,
                cbar_kws={'label': 'Hệ số Spearman ρ'}, ax=ax)
    ax.set_title('Ma trận tương quan Spearman giữa các biến số')
    plt.tight_layout()
    plt.show()


def strongest_correlations(correlations, n=8):
    """Trả về n cặp có trị tuyệt đối tương quan lớn nhất, không lặp cặp."""
    mask_upper = np.triu(np.ones_like(correlations, dtype=bool))
    pairs = correlations.where(~mask_upper).stack()
    return pairs.reindex(pairs.abs().sort_values(ascending=False).index).head(n)


def plot_cancellation_overview(data, min_segment_count=100):
    """So tỷ lệ hủy theo khách sạn, đặt cọc, phân khúc và loại khách."""
    overall_cancel_rate = data['is_canceled'].mean() * 100

    def plot_cancel_rate(ax, column, min_count=0):
        """Vẽ tỷ lệ hủy (%) theo từng nhóm của một cột phân loại, kèm số booking n."""
        stats = data.groupby(column)['is_canceled'].agg(cancel_rate='mean', n='size')
        stats = stats[stats['n'] >= min_count].sort_values('cancel_rate')
        stats['cancel_rate'] *= 100
        ax.barh(stats.index.astype(str), stats['cancel_rate'], color='#c0392b', alpha=0.8)
        ax.axvline(overall_cancel_rate, color='black', ls='--',
                   label=f'Chung: {overall_cancel_rate:.1f}%')
        for i, (rate, n) in enumerate(zip(stats['cancel_rate'], stats['n'])):
            ax.text(rate + 1, i, f'{rate:.1f}% (n={n:,})', va='center', fontsize=8.5)
        ax.set(title=f'Tỷ lệ hủy theo {column}', xlabel='Tỷ lệ hủy (%)', ylabel='', xlim=(0, 125))
        ax.legend(loc='lower right', fontsize=8)

    fig, axes = plt.subplots(2, 2, figsize=(16, 9))
    plot_cancel_rate(axes[0, 0], 'hotel')
    plot_cancel_rate(axes[0, 1], 'deposit_type')
    plot_cancel_rate(axes[1, 0], 'market_segment', min_count=min_segment_count)
    plot_cancel_rate(axes[1, 1], 'customer_type')
    plt.tight_layout()
    plt.show()


def plot_lead_time_cancellations(lead_cancel, palette):
    """Vẽ tỷ lệ hủy theo khách sạn từ bảng lead time đã tổng hợp."""
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.pointplot(data=lead_cancel, x='lead_bin', y='cancel_rate', hue='hotel',
                  palette=palette, markers='o', errorbar=None, ax=ax)
    ax.yaxis.set_major_formatter(mtick.PercentFormatter())
    ax.set(title='Tỷ lệ hủy theo khoảng thời gian đặt trước',
           xlabel='lead_time (ngày)', ylabel='Tỷ lệ hủy', ylim=(0, 80))
    ax.legend(title='Khách sạn')
    fig.text(0.5, 0.01, 'Tỷ lệ hủy tính cả Canceled và No-Show (is_canceled = 1).',
             ha='center', fontsize=9)
    plt.tight_layout(rect=(0, 0.05, 1, 1))
    plt.show()


def plot_monthly_patterns(monthly, monthly_adr, palette):
    """Vẽ booking, tỷ lệ hủy và ADR trung vị theo tháng, không lọc thêm dữ liệu."""
    fig, axes = plt.subplots(3, 1, figsize=(14, 12), sharex=True)
    sns.lineplot(data=monthly, x='month_start', y='n_bookings', hue='hotel', palette=palette,
                 marker='o', ax=axes[0])
    axes[0].set(title='(a) Số booking theo tháng đến', ylabel='Số booking theo tháng đến')

    sns.lineplot(data=monthly, x='month_start', y='cancel_rate', hue='hotel', palette=palette,
                 marker='o', ax=axes[1])
    axes[1].yaxis.set_major_formatter(mtick.PercentFormatter())
    axes[1].set(title='(b) Tỷ lệ hủy theo tháng đến', ylabel='Tỷ lệ hủy')

    sns.lineplot(data=monthly_adr, x='month_start', y='median_adr', hue='hotel', palette=palette,
                 marker='o', ax=axes[2])
    axes[2].set(title='(c) adr trung vị theo tháng (booking không hủy, adr > 0)',
                ylabel='adr trung vị (đơn vị tiền tệ gốc/đêm)', xlabel='Tháng đến')

    for ax in axes:
        ax.legend(title='Khách sạn', loc='upper left')
    fig.text(0.5, 0.01, 'Tỷ lệ hủy tính cả Canceled và No-Show (is_canceled = 1).',
             ha='center', fontsize=9)
    plt.tight_layout(rect=(0, 0.05, 1, 1))
    plt.show()


def summarize_duplicates(data, columns, duplicate_mask):
    """Báo số booking và tỷ lệ dòng trùng sau lần đầu theo từng nhóm."""
    dup_tables = []
    for col in columns:
        table = pd.DataFrame({
            'n_booking': data.groupby(col).size(),
            'dup_%': duplicate_mask.groupby(data[col]).mean() * 100,
        })
        table.index = pd.MultiIndex.from_product([[col], table.index.astype(str)],
                                                 names=['cột', 'nhóm'])
        dup_tables.append(table)
    return pd.concat(dup_tables)


def summarize_categories(data, columns):
    """Tóm tắt số mức, nhóm phổ biến và tỷ lệ trên các giá trị không thiếu."""
    summary_rows = {}
    for col in columns:
        shares = data[col].value_counts(normalize=True) * 100   # % trên các dòng có giá trị
        summary_rows[col] = {
            'n_unique': data[col].nunique(),
            'top_value': shares.index[0],
            'top_%': round(shares.iloc[0], 1),
            'top_3': list(shares.index[:3]),
        }

    categorical_summary = pd.DataFrame(summary_rows).T.sort_values('n_unique')
    return categorical_summary


def check_label_formats(data, columns):
    """So số mức trước/sau strip và lower trên bản xem tạm, không sửa nhãn."""
    format_check = pd.DataFrame({
        'n_unique_gốc': {c: data[c].nunique() for c in columns},
        'n_unique_sau_chuẩn_hóa': {c: data[c].dropna().astype(str).str.strip().str.lower().nunique()
                                   for c in columns},
    })
    format_check['số_mức_bị_gộp'] = (
        format_check['n_unique_gốc'] - format_check['n_unique_sau_chuẩn_hóa']
    )
    return format_check


def find_special_labels(data, columns):
    """Tìm Undefined và mã country khác độ dài 3; chỉ báo cáo, không chuẩn hóa."""
    unexpected_records = []
    total_rows = len(data)

    for col in columns:
        # 1. Kiểm tra nhãn 'Undefined'
        cnt_undef = (data[col] == 'Undefined').sum()
        if cnt_undef > 0:
            unexpected_records.append({
                'variable': col,
                'unexpected_value': 'Undefined',
                'count': cnt_undef,
                'percentage (%)': round((cnt_undef / total_rows) * 100, 2)
            })

        # 2. Cột country: tìm các mã không có đúng 3 ký tự như các mã còn lại
        if col == 'country':
            codes = data['country'].dropna()
            bad_codes = codes[codes.str.len() != 3].value_counts()
            for code, cnt in bad_codes.items():
                unexpected_records.append({
                    'variable': 'country',
                    'unexpected_value': f'{code} (mã {len(code)} ký tự)',
                    'count': cnt,
                    'percentage (%)': round((cnt / total_rows) * 100, 2)
                })

    unexpected_df = pd.DataFrame(unexpected_records)
    return unexpected_df


def summarize_rare_categories(data, columns, threshold=0.01):
    """Báo số mức hiếm theo tỷ lệ trong các giá trị không thiếu; không gộp mức."""
    rare_rows = {}
    for col in columns:
        counts = data[col].value_counts()
        rare = counts[counts / counts.sum() < threshold]
        rare_rows[col] = {
            'Số mức': len(counts),
            'Số mức hiếm': len(rare),
            '% booking thuộc mức hiếm': rare.sum() / counts.sum() * 100,
        }

    rare_table = pd.DataFrame(rare_rows).T
    return rare_table

