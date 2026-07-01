#!/usr/bin/env python3
"""
解析小艺/AI助手返回的健康数据文本，输出结构化 JSON。
支持两种输入模式：
1. 汇总文本：周级汇总，包含平均值和趋势
2. 逐日文本：单日或多日逐条记录

用法：
    python3 parse_health_data.py --input raw_text.txt --output parsed.json --brand huawei
    python3 parse_health_data.py --input raw_text.txt --output parsed.csv --format csv
"""

import re
import json
import csv
import sys
import argparse
from datetime import datetime
from typing import Dict, List, Optional, Any


def parse_summary_text(text: str) -> Dict[str, Any]:
    """
    解析小艺汇总格式的健康数据文本。
    返回包含各模块结构化数据的字典。
    """
    result = {
        "metadata": {
            "parsed_at": datetime.now().isoformat(),
            "brand": "huawei",
            "source": "xiaoyi",
            "format": "summary"
        },
        "sleep": {},
        "exercise": {},
        "heart_rate": {},
        "blood_oxygen": {},
        "stress": {},
        "heart_health": {},
        "raw_text": text
    }

    # 睡眠模块
    sleep_patterns = {
        "average_bedtime": r"平均入睡时间[：:]\s*(.*?)(?:\n|$)",
        "average_wake_time": r"平均醒来时间[：:]\s*(.*?)(?:\n|$)",
        "average_total": r"平均睡眠总时长[：:]\s*(.*?)(?:\n|$)",
        "average_deep": r"平均深睡时长[：:]\s*(.*?)(?:\n|$)",
        "average_light": r"平均浅睡时长[：:]\s*(.*?)(?:\n|$)",
        "average_rem": r"平均REM睡眠时长[：:]\s*(.*?)(?:\n|$)",
        "score": r"睡眠评分[：:]\s*(.*?)(?:\n|$)"
    }
    for key, pattern in sleep_patterns.items():
        match = re.search(pattern, text)
        if match:
            result["sleep"][key] = _clean_value(match.group(1))

    # 运动模块
    exercise_patterns = {
        "total_count": r"本周运动总次数[：:]\s*(.*?)(?:\n|$)",
        "total_duration": r"运动总时长[：:]\s*(.*?)(?:\n|$)",
        "details": r"主要运动类型和每次时长[：:]\s*(.*?)(?:\n|$)"
    }
    for key, pattern in exercise_patterns.items():
        match = re.search(pattern, text)
        if match:
            result["exercise"][key] = _clean_value(match.group(1))

    # 心率模块
    hr_patterns = {
        "resting": r"静息心率[：:]\s*(.*?)(?:\n|$)",
        "alerts": r"心率过高/过低提醒[：:]\s*(.*?)(?:\n|$)"
    }
    for key, pattern in hr_patterns.items():
        match = re.search(pattern, text)
        if match:
            result["heart_rate"][key] = _clean_value(match.group(1))

    # 血氧模块
    bo_patterns = {
        "average": r"血氧饱和度[：:]\s*(.*?)(?:\n|$)",
        "low_count": r"低于95%次数[：:]\s*(.*?)(?:\n|$)"
    }
    for key, pattern in bo_patterns.items():
        match = re.search(pattern, text)
        if match:
            result["blood_oxygen"][key] = _clean_value(match.group(1))

    # 压力模块
    stress_patterns = {
        "score": r"压力评分[：:]\s*(.*?)(?:\n|$)",
        "alerts": r"压力过高提醒[：:]\s*(.*?)(?:\n|$)"
    }
    for key, pattern in stress_patterns.items():
        match = re.search(pattern, text)
        if match:
            result["stress"][key] = _clean_value(match.group(1))

    # 心脏健康模块（HRV）
    hh_patterns = {
        "hrv_index": r"心率变异性HRV指数[：:]\s*(.*?)(?:\n|$)",
        "hrv_trend": r"心率变异性趋势[：:]\s*(.*?)(?:\n|$)",
        "alerts": r"心脏健康异常提醒[：:]\s*(.*?)(?:\n|$)"
    }
    for key, pattern in hh_patterns.items():
        match = re.search(pattern, text)
        if match:
            result["heart_health"][key] = _clean_value(match.group(1))

    # 尝试提取 HRV 趋势序列
    if "hrv_trend" in result["heart_health"]:
        trend_str = result["heart_health"]["hrv_trend"]
        hrv_values = _extract_number_sequence(trend_str)
        if hrv_values:
            result["heart_health"]["hrv_values"] = hrv_values

    return result


def parse_daily_text(text: str) -> List[Dict[str, Any]]:
    """
    解析逐日格式的健康数据文本。
    假设每行包含日期和多个指标，返回记录列表。
    """
    records = []
    lines = text.strip().split("\n")

    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        # 尝试匹配日期格式：2026/6/23 或 6/23 或 2026-06-23
        date_match = re.match(r"(\d{4}[-/])?(\d{1,2})[-/](\d{1,2})", line)
        if not date_match:
            continue

        year, month, day = None, None, None
        if date_match.group(1):
            year = int(date_match.group(1).replace("-", "").replace("/", ""))
        month = int(date_match.group(2))
        day = int(date_match.group(3))

        if year is None:
            year = datetime.now().year

        record = {
            "date": f"{year:04d}-{month:02d}-{day:02d}",
            "raw": line
        }

        # 提取常见指标
        metrics = {
            "resting_hr": r"静息心率[：:]\s*(\d+)",
            "max_hr": r"最高心率[：:]\s*(\d+)",
            "min_hr": r"最低心率[：:]\s*(\d+)",
            "total_sleep": r"睡眠总时长[：:]\s*([\d:]+|\d+\.?\d*)",
            "deep_sleep": r"深睡[：:]\s*([\d:]+|\d+\.?\d*)",
            "light_sleep": r"浅睡[：:]\s*([\d:]+|\d+\.?\d*)",
            "hrv": r"HRV[：:]\s*(\d+)",
            "blood_oxygen": r"血氧[：:]\s*(\d+)"
        }

        for key, pattern in metrics.items():
            match = re.search(pattern, line)
            if match:
                record[key] = _to_number(match.group(1))

        records.append(record)

    return records


def _extract_number_sequence(text: str) -> List[Optional[int]]:
    """从趋势字符串中提取数字序列，如 '51→58→62→50' 或 '51,58,62,50'。"""
    if not text or text == "未查询到":
        return []

    # 替换箭头、逗号、空格为统一分隔符
    normalized = re.sub(r"[→\-\s，,]+", ",", text)
    values = []
    for v in normalized.split(","):
        v = v.strip()
        if v and re.match(r"^\d+\.?\d*$", v):
            values.append(int(float(v)))
        elif v:
            values.append(None)
    return values


def _clean_value(value: str) -> str:
    """清理字段值，处理未查询到、空值等情况。"""
    value = value.strip()
    if value in ["", "未查询到", "无", "--", "N/A"]:
        return None
    return value


def _to_number(value: str) -> Optional[float]:
    """将字符串转换为数字，支持 '8:30' 这样的时长。"""
    if value is None:
        return None
    value = value.strip()
    if ":" in value:
        parts = value.split(":")
        return float(parts[0]) + float(parts[1]) / 60
    try:
        return float(value)
    except ValueError:
        return None


def main():
    parser = argparse.ArgumentParser(description="Parse health data text from AI assistants")
    parser.add_argument("--input", "-i", required=True, help="Input text file")
    parser.add_argument("--output", "-o", required=True, help="Output file")
    parser.add_argument("--format", "-f", choices=["json", "csv"], default="json", help="Output format")
    parser.add_argument("--brand", "-b", default="huawei", help="Brand/source of data")
    parser.add_argument("--mode", "-m", choices=["summary", "daily", "auto"], default="auto",
                        help="Parsing mode: summary, daily, or auto-detect")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        text = f.read()

    if args.mode == "auto":
        # 自动检测：如果有多个日期行，用逐日模式；否则用汇总模式
        if re.search(r"\d{4}[-/]\d{1,2}[-/]\d{1,2}", text) or \
           len(re.findall(r"\d{1,2}[-/]\d{1,2}", text)) > 3:
            mode = "daily"
        else:
            mode = "summary"
    else:
        mode = args.mode

    if mode == "daily":
        records = parse_daily_text(text)
        result = {
            "metadata": {
                "parsed_at": datetime.now().isoformat(),
                "brand": args.brand,
                "source": "xiaoyi",
                "format": "daily",
                "record_count": len(records)
            },
            "records": records,
            "raw_text": text
        }
    else:
        result = parse_summary_text(text)

    if args.format == "json":
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
    elif args.format == "csv":
        if mode == "daily":
            if records:
                keys = set()
                for r in records:
                    keys.update(r.keys())
                keys.discard("raw")
                keys = ["date"] + sorted(keys - {"date"})
                with open(args.output, "w", encoding="utf-8", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=keys)
                    writer.writeheader()
                    for r in records:
                        writer.writerow({k: r.get(k, "") for k in keys})
        else:
            raise ValueError("CSV output only supported for daily mode")

    print(f"Parsed {mode} data: {args.output}")


if __name__ == "__main__":
    main()
