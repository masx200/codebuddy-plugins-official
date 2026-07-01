#!/usr/bin/env python3
"""
根据身体状态数据生成周报 Markdown。

用法：
    python3 generate_weekly_report.py --input history.json --output report.md
    python3 generate_weekly_report.py --input history.json --output report.md --week 2026W27
"""

import json
import argparse
import statistics
from datetime import datetime, timedelta
from typing import List, Dict, Any


def load_history(path: str) -> List[Dict[str, Any]]:
    """加载历史数据。"""
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if isinstance(data, list):
        return data
    elif isinstance(data, dict) and 'records' in data:
        return data['records']
    else:
        raise ValueError("Unsupported history format")


def filter_week(records: List[Dict[str, Any]], week_str: str) -> List[Dict[str, Any]]:
    """按周筛选记录。"""
    if not week_str:
        return records

    # 解析 ISO 周格式：2026W27
    match = __import__('re').match(r'(\d{4})W(\d{1,2})', week_str)
    if not match:
        return records

    year = int(match.group(1))
    week = int(match.group(2))

    # 找到该周的起止日期
    from datetime import date
    jan4 = date(year, 1, 4)
    start = jan4 - timedelta(days=jan4.isoweekday() - 1) + timedelta(weeks=week-1)
    end = start + timedelta(days=6)

    start_str = start.strftime('%Y-%m-%d')
    end_str = end.strftime('%Y-%m-%d')

    return [r for r in records if start_str <= r.get('date', '') <= end_str]


def calculate_stats(values: List[float]) -> Dict[str, Any]:
    """计算基本统计量。"""
    clean = [v for v in values if v is not None]
    if not clean:
        return None

    stats = {
        'count': len(clean),
        'min': min(clean),
        'max': max(clean),
        'avg': round(statistics.mean(clean), 1),
    }
    if len(clean) > 1:
        stats['std'] = round(statistics.stdev(clean), 2)
    else:
        stats['std'] = 0

    # 变化率（首尾对比）
    if len(clean) >= 2:
        first = clean[0]
        last = clean[-1]
        if first != 0:
            stats['change_pct'] = round((last - first) / first * 100, 1)
        else:
            stats['change_pct'] = 0
    return stats


def find_abnormal_days(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """根据阈值找出异常日期。"""
    abnormal = []
    for r in records:
        date = r.get('date')
        issues = []

        hrv = r.get('hrv')
        if hrv is not None and hrv < 50:
            issues.append(f'HRV {hrv} < 50')

        resting_hr = r.get('resting_hr')
        if resting_hr is not None and resting_hr > 70:
            issues.append(f'静息心率 {resting_hr} > 70')

        deep_sleep = r.get('deep_sleep')
        if deep_sleep is not None and deep_sleep < 90:
            issues.append(f'深睡 {deep_sleep}min < 90')

        blood_oxygen = r.get('blood_oxygen')
        if blood_oxygen is not None and blood_oxygen < 95:
            issues.append(f'血氧 {blood_oxygen}% < 95')

        max_hr = r.get('max_hr')
        if max_hr is not None and max_hr > 140:
            issues.append(f'最高心率 {max_hr} > 140')

        if issues:
            abnormal.append({'date': date, 'issues': issues, 'raw': r})

    return abnormal


def generate_report(records: List[Dict[str, Any]], week_str: str = None) -> str:
    """生成周报 Markdown。"""
    records = sorted(records, key=lambda x: x.get('date', ''))
    if not records:
        return "# 健康周报\n\n无数据。"

    start_date = records[0].get('date')
    end_date = records[-1].get('date')

    title = f'# 健康周报_{week_str if week_str else "ALL"}'

    # 提取指标
    hrv = [r.get('hrv') for r in records]
    resting_hr = [r.get('resting_hr') for r in records]
    max_hr = [r.get('max_hr') for r in records]
    min_hr = [r.get('min_hr') for r in records]
    deep_sleep = [r.get('deep_sleep') for r in records]
    total_sleep = [r.get('total_sleep') for r in records]
    blood_oxygen = [r.get('blood_oxygen') for r in records]

    hrv_stats = calculate_stats(hrv)
    hr_stats = calculate_stats(resting_hr)
    deep_stats = calculate_stats(deep_sleep)
    bo_stats = calculate_stats(blood_oxygen)

    abnormal_days = find_abnormal_days(records)

    lines = [title, '', f'**统计周期**：{start_date} ~ {end_date}', '', '## 一、核心指标统计']

    # 指标表
    lines.append('')
    lines.append('| 指标 | 均值 | 最低 | 最高 | 变化 | 状态 |')
    lines.append('|------|------|------|------|------|------|')

    def status_badge(value, thresholds, reverse=False):
        """阈值判断：reverse=True 表示越低越好。"""
        if value is None:
            return '-'
        if reverse:
            if value < thresholds[0]:
                return '✅'
            elif value < thresholds[1]:
                return '⚠️'
            else:
                return '❌'
        else:
            if value > thresholds[1]:
                return '❌'
            elif value > thresholds[0]:
                return '⚠️'
            else:
                return '✅'

    hrv_status = status_badge(hrv_stats['avg'] if hrv_stats else None, [50, 65], reverse=True) if hrv_stats else '-'
    hr_status = status_badge(hr_stats['avg'] if hr_stats else None, [70, 75]) if hr_stats else '-'
    deep_status = status_badge(deep_stats['avg'] if deep_stats else None, [90, 120], reverse=True) if deep_stats else '-'

    if hrv_stats:
        change = f"{hrv_stats['change_pct']:+.1f}%" if 'change_pct' in hrv_stats else '-'
        lines.append(f"| HRV (ms) | {hrv_stats['avg']} | {hrv_stats['min']} | {hrv_stats['max']} | {change} | {hrv_status} |")
    if hr_stats:
        change = f"{hr_stats['change_pct']:+.1f}%" if 'change_pct' in hr_stats else '-'
        lines.append(f"| 静息心率 (bpm) | {hr_stats['avg']} | {hr_stats['min']} | {hr_stats['max']} | {change} | {hr_status} |")
    if deep_stats:
        change = f"{deep_stats['change_pct']:+.1f}%" if 'change_pct' in deep_stats else '-'
        lines.append(f"| 深睡 (min) | {deep_stats['avg']} | {deep_stats['min']} | {deep_stats['max']} | {change} | {deep_status} |")
    if bo_stats:
        change = f"{bo_stats['change_pct']:+.1f}%" if 'change_pct' in bo_stats else '-'
        lines.append(f"| 血氧 (%) | {bo_stats['avg']} | {bo_stats['min']} | {bo_stats['max']} | {change} | - |")

    # 异常日
    lines.append('')
    lines.append('## 二、异常日期')
    if abnormal_days:
        lines.append('')
        for a in abnormal_days:
            lines.append(f"- **{a['date']}**：{'；'.join(a['issues'])}")
    else:
        lines.append('')
        lines.append('本周未发现明显异常。')

    # 关键发现
    lines.append('')
    lines.append('## 三、关键发现')
    lines.append('')

    findings = []
    if hrv_stats and 'change_pct' in hrv_stats and hrv_stats['change_pct'] < -15:
        findings.append(f"HRV 较周期初下降 {abs(hrv_stats['change_pct'])}%，提示身体恢复能力下降，需关注疲劳和压力。")
    if hrv_stats and hrv_stats['avg'] < 50:
        findings.append(f"HRV 均值 {hrv_stats['avg']}ms 低于 50ms，整体恢复能力处于警戒线以下。")
    if hr_stats and 'change_pct' in hr_stats and hr_stats['change_pct'] > 10:
        findings.append(f"静息心率较周期初上升 {hr_stats['change_pct']}%，可能与疲劳、睡眠差或压力有关。")
    if deep_stats and 'change_pct' in deep_stats and deep_stats['change_pct'] < -20:
        findings.append(f"深睡时长较周期初下降 {abs(deep_stats['change_pct'])}%，建议提前入睡时间并控制睡前刺激。")
    if deep_stats and 'change_pct' in deep_stats and deep_stats['change_pct'] > 20:
        findings.append(f"深睡时长较周期初上升 {deep_stats['change_pct']}%，睡眠质量有所改善，建议保持当前入睡节奏。")

    if not findings:
        findings.append('本周指标整体平稳，建议保持当前节奏。')

    for f in findings:
        lines.append(f"- {f}")

    # 建议
    lines.append('')
    lines.append('## 四、改进建议')
    lines.append('')

    if hrv_status in ['⚠️', '❌']:
        lines.append('- HRV 偏低：增加恢复性活动，降低训练强度，保证睡眠。')
    if hr_status in ['⚠️', '❌']:
        lines.append('- 静息心率偏高：排查疲劳、咖啡因、酒精和睡眠因素。')
    if deep_status in ['⚠️', '❌']:
        lines.append('- 深睡不足：尝试 22:30 前入睡，睡前减少屏幕和进食。')

    if not any(s in ['⚠️', '❌'] for s in [hrv_status, hr_status, deep_status]):
        lines.append('- 状态良好，维持当前作息和运动节奏。')

    lines.append('')
    lines.append('## 五、原始数据')
    lines.append('')
    lines.append('详见同目录 `健康原始数据_*.md`。')

    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='Generate weekly health report')
    parser.add_argument('--input', '-i', required=True, help='Input JSON history file')
    parser.add_argument('--output', '-o', required=True, help='Output Markdown path')
    parser.add_argument('--week', '-w', help='ISO week string, e.g. 2026W27')
    args = parser.parse_args()

    records = load_history(args.input)
    if args.week:
        records = filter_week(records, args.week)

    report = generate_report(records, week_str=args.week)
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f'Weekly report saved: {args.output}')


if __name__ == '__main__':
    main()
