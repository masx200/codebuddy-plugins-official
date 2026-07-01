#!/usr/bin/env python3
"""
根据身体状态数据生成趋势图。
支持输入：JSON 格式的历史数据记录列表。

用法：
    python3 generate_trend_chart.py --input history.json --output trend.png
    python3 generate_trend_chart.py --input history.json --output trend.png --theme dark
"""

import json
import argparse
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.font_manager import FontProperties
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Any


CHINESE_FONT_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
CHINESE_BOLD_PATH = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'


def load_fonts():
    """加载中文字体。"""
    return {
        'regular': FontProperties(fname=CHINESE_FONT_PATH, size=10),
        'bold': FontProperties(fname=CHINESE_BOLD_PATH, size=10),
        'title': FontProperties(fname=CHINESE_BOLD_PATH, size=14),
        'suptitle': FontProperties(fname=CHINESE_BOLD_PATH, size=18),
        'small': FontProperties(fname=CHINESE_FONT_PATH, size=8)
    }


def load_history(path: str) -> List[Dict[str, Any]]:
    """加载历史数据，支持数组或 parse_health_data.py 的输出格式。"""
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if isinstance(data, list):
        return data
    elif isinstance(data, dict) and 'records' in data:
        return data['records']
    elif isinstance(data, dict):
        # 汇总模式：需要转换
        return [data]
    else:
        raise ValueError("Unsupported history format")


def prepare_data(records: List[Dict[str, Any]]) -> Dict[str, List]:
    """把记录整理成按日期排序的指标序列。"""
    records = sorted(records, key=lambda x: x.get('date', ''))

    dates = []
    hrv = []
    resting_hr = []
    max_hr = []
    min_hr = []
    deep_sleep = []
    total_sleep = []
    blood_oxygen = []
    stress = []

    for r in records:
        date_str = r.get('date')
        if not date_str:
            continue
        try:
            d = datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            continue

        dates.append(d)
        hrv.append(r.get('hrv'))
        resting_hr.append(r.get('resting_hr'))
        max_hr.append(r.get('max_hr'))
        min_hr.append(r.get('min_hr'))
        deep_sleep.append(r.get('deep_sleep'))
        total_sleep.append(r.get('total_sleep'))
        blood_oxygen.append(r.get('blood_oxygen'))
        stress.append(r.get('stress'))

    return {
        'dates': dates,
        'hrv': hrv,
        'resting_hr': resting_hr,
        'max_hr': max_hr,
        'min_hr': min_hr,
        'deep_sleep': deep_sleep,
        'total_sleep': total_sleep,
        'blood_oxygen': blood_oxygen,
        'stress': stress
    }


def setup_axes(ax, fonts, theme):
    """设置坐标轴样式。"""
    if theme == 'dark':
        bg_color = '#0f172a'
        grid_color = '#334155'
        text_color = '#f8fafc'
    else:
        bg_color = '#ffffff'
        grid_color = '#e2e8f0'
        text_color = '#1e293b'

    ax.set_facecolor(bg_color)
    ax.tick_params(colors=text_color, labelsize=9)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontproperties(fonts['small'])
    ax.grid(True, alpha=0.3, color=grid_color)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for spine in ax.spines.values():
        spine.set_color(grid_color)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%m/%d'))


def generate_chart(data: Dict[str, List], output_path: str, title: str = None, theme: str = 'dark'):
    """生成 4 合 1 趋势图。"""
    fonts = load_fonts()

    if theme == 'dark':
        bg_color = '#0f172a'
        text_color = '#f8fafc'
        hrv_color = '#38bdf8'
        hr_color = '#a78bfa'
        deep_color = '#fbbf24'
        range_fill = '#0ea5e9'
        accent_red = '#f87171'
        accent_green = '#4ade80'
    else:
        bg_color = '#ffffff'
        text_color = '#1e293b'
        hrv_color = '#0284c7'
        hr_color = '#7c3aed'
        deep_color = '#d97706'
        range_fill = '#0ea5e9'
        accent_red = '#dc2626'
        accent_green = '#16a34a'

    dates = data['dates']
    if not dates:
        raise ValueError("No valid date records found")

    fig, axes = plt.subplots(2, 2, figsize=(14, 10), facecolor=bg_color)
    if title:
        fig.suptitle(title, fontproperties=fonts['suptitle'], color=text_color, y=0.98)

    hrv = data['hrv']
    resting_hr = data['resting_hr']
    max_hr = data['max_hr']
    min_hr = data['min_hr']
    deep_sleep = data['deep_sleep']

    # Panel 1: HRV
    ax1 = axes[0, 0]
    hrv_values = [v for v in hrv if v is not None]
    hrv_dates = [d for d, v in zip(dates, hrv) if v is not None]
    if hrv_values:
        ax1.plot(hrv_dates, hrv_values, 'o-', color=hrv_color, linewidth=2.5,
                 markersize=8, markerfacecolor=bg_color, markeredgewidth=2)
        ax1.fill_between(hrv_dates, hrv_values, alpha=0.15, color=hrv_color)
    ax1.set_title('HRV 心率变异性', fontproperties=fonts['title'], color=text_color, pad=10)
    ax1.set_ylabel('ms', fontproperties=fonts['regular'], color='#94a3b8')
    setup_axes(ax1, fonts, theme)
    ax1.axhline(y=50, color=accent_red, linestyle='--', alpha=0.6, linewidth=1.5)
    ax1.text(dates[-1], 51, '警戒线 50', color=accent_red, fontproperties=fonts['small'], va='bottom', ha='right')
    if hrv_values:
        ax1.set_ylim(min(hrv_values) - 5, max(hrv_values) + 5)

    # Panel 2: Resting HR
    ax2 = axes[0, 1]
    hr_values = [v for v in resting_hr if v is not None]
    hr_dates = [d for d, v in zip(dates, resting_hr) if v is not None]
    if hr_values:
        ax2.plot(hr_dates, hr_values, 's-', color=hr_color, linewidth=2.5,
                 markersize=8, markerfacecolor=bg_color, markeredgewidth=2)
    ax2.set_title('静息心率', fontproperties=fonts['title'], color=text_color, pad=10)
    ax2.set_ylabel('bpm', fontproperties=fonts['regular'], color='#94a3b8')
    setup_axes(ax2, fonts, theme)
    ax2.axhline(y=70, color=accent_red, linestyle='--', alpha=0.6, linewidth=1.5)
    ax2.text(dates[-1], 71, '警戒线 70', color=accent_red, fontproperties=fonts['small'], va='bottom', ha='right')
    if hr_values:
        ax2.set_ylim(min(hr_values) - 3, max(hr_values) + 3)

    # Panel 3: Deep Sleep
    ax3 = axes[1, 0]
    ds_values = [v if v is not None else 0 for v in deep_sleep]
    colors = [accent_red if (v is not None and v < 90) else accent_green if (v is not None and v >= 120) else deep_color
              for v in deep_sleep]
    ax3.bar(dates, ds_values, color=colors, width=0.6, alpha=0.85)
    ax3.set_title('深睡时长', fontproperties=fonts['title'], color=text_color, pad=10)
    ax3.set_ylabel('分钟', fontproperties=fonts['regular'], color='#94a3b8')
    setup_axes(ax3, fonts, theme)
    ax3.set_ylim(0, max(ds_values + [90]) * 1.15)
    ax3.axhline(y=90, color=accent_red, linestyle='--', alpha=0.6, linewidth=1.5)
    for d, v in zip(dates, deep_sleep):
        if v is not None:
            ax3.text(d, v + 5, str(int(v)), ha='center', color=text_color,
                     fontproperties=fonts['small'])

    # Panel 4: Heart Rate Range
    ax4 = axes[1, 1]
    max_values = [v for v in max_hr if v is not None]
    min_values = [v for v in min_hr if v is not None]
    rest_values = [v for v in resting_hr if v is not None]
    range_dates = [d for d, mx in zip(dates, max_hr) if mx is not None]
    min_dates = [d for d, mn in zip(dates, min_hr) if mn is not None]
    rest_dates = [d for d, r in zip(dates, resting_hr) if r is not None]

    if max_values and min_values and len(max_values) == len(min_values):
        ax4.fill_between(range_dates, min_values, max_values, alpha=0.3, color=range_fill)
    if min_values:
        ax4.plot(min_dates, min_values, 'o-', color='#22d3ee', linewidth=1.5, markersize=5)
    if max_values:
        ax4.plot(range_dates, max_values, 'o-', color=accent_red, linewidth=1.5, markersize=5)
    if rest_values:
        ax4.plot(rest_dates, rest_values, 'o-', color='#facc15', linewidth=2.5, markersize=6)

    ax4.set_title('心率范围 & 静息心率', fontproperties=fonts['title'], color=text_color, pad=10)
    ax4.set_ylabel('bpm', fontproperties=fonts['regular'], color='#94a3b8')
    setup_axes(ax4, fonts, theme)

    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color=range_fill, lw=8, alpha=0.3, label='心率范围'),
        Line2D([0], [0], color='#22d3ee', marker='o', lw=1.5, label='最低'),
        Line2D([0], [0], color=accent_red, marker='o', lw=1.5, label='最高'),
        Line2D([0], [0], color='#facc15', marker='o', lw=2.5, label='静息')
    ]
    ax4.legend(handles=legend_elements, loc='upper left', facecolor=bg_color,
               edgecolor='#334155', labelcolor=text_color, prop=fonts['small'])

    # Footer
    start_date = dates[0].strftime('%Y/%m/%d')
    end_date = dates[-1].strftime('%Y/%m/%d')
    fig.text(0.5, 0.01, f'身体状态趋势图 ｜ {start_date} ~ {end_date}',
             ha='center', color='#94a3b8', fontproperties=fonts['regular'], fontsize=11)

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(output_path, dpi=150, facecolor=bg_color, bbox_inches='tight', pad_inches=0.3)
    plt.close()
    print(f'Trend chart saved: {output_path}')


def main():
    parser = argparse.ArgumentParser(description='Generate health trend chart')
    parser.add_argument('--input', '-i', required=True, help='Input JSON history file')
    parser.add_argument('--output', '-o', required=True, help='Output PNG path')
    parser.add_argument('--title', '-t', default='身体状态趋势图', help='Chart title')
    parser.add_argument('--theme', choices=['dark', 'light'], default='dark', help='Chart theme')
    args = parser.parse_args()

    records = load_history(args.input)
    data = prepare_data(records)
    generate_chart(data, args.output, title=args.title, theme=args.theme)


if __name__ == '__main__':
    main()
