# 身体状态数据 Schema

> 定义健康数据的字段、类型和存储格式。v1.0 聚焦日级记录，后续可扩展小时级/分钟级。

## 一、日级记录格式（JSON）

```json
{
  "date": "2026-06-23",
  "bedtime": "23:15",
  "wake_time": "07:20",
  "total_sleep": 7.5,
  "deep_sleep": 101,
  "light_sleep": 240,
  "rem_sleep": 90,
  "sleep_score": 82,
  "resting_hr": 62,
  "max_hr": 132,
  "min_hr": 50,
  "hrv": 51,
  "blood_oxygen": 98,
  "blood_oxygen_min": 94,
  "stress": 45,
  "exercise_count": 1,
  "exercise_duration": 30,
  "exercise_type": "壶铃",
  "heart_alerts": "无",
  "stress_alerts": "无",
  "source": "huawei_xiaoyi",
  "notes": ""
}
```

## 二、字段说明

| 字段 | 类型 | 单位 | 说明 |
|------|------|------|------|
| `date` | string | - | 日期，YYYY-MM-DD |
| `bedtime` | string | - | 入睡时间，HH:MM |
| `wake_time` | string | - | 醒来时间，HH:MM |
| `total_sleep` | float | 小时 | 总睡眠时长 |
| `deep_sleep` | int | 分钟 | 深睡时长 |
| `light_sleep` | int | 分钟 | 浅睡时长 |
| `rem_sleep` | int | 分钟 | REM睡眠时长 |
| `sleep_score` | int | 0-100 | 睡眠评分 |
| `resting_hr` | int | bpm | 静息心率 |
| `max_hr` | int | bpm | 当日最高心率 |
| `min_hr` | int | bpm | 当日最低心率 |
| `hrv` | int | ms | 心率变异性 RMSSD |
| `blood_oxygen` | int | % | 平均血氧 |
| `blood_oxygen_min` | int | % | 最低血氧 |
| `stress` | int | 0-100 | 平均压力评分 |
| `exercise_count` | int | 次 | 运动次数 |
| `exercise_duration` | int | 分钟 | 运动总时长 |
| `exercise_type` | string | - | 主要运动类型 |
| `heart_alerts` | string | - | 心脏健康异常提醒 |
| `stress_alerts` | string | - | 压力异常提醒 |
| `source` | string | - | 数据来源 |
| `notes` | string | - | 备注 |

## 三、文件命名规范

| 类型 | 命名 | 示例 |
|------|------|------|
| 原始数据 | `健康原始数据_YYYYWww.md` | `健康原始数据_2026W27.md` |
| 周报 | `健康周报_YYYYWww.md` | `健康周报_2026W27.md` |
| 趋势图 | `身体数据趋势图_YYYYMMDD_YYYYMMDD.png` | `身体数据趋势图_20260623_20260701.png` |
| 综合分析 | `身体数据综合分析_YYYYMMDD_YYYYMMDD.md` | `身体数据综合分析_20260623_20260701.md` |
| 数据日历 | `数据覆盖日历.json` | `数据覆盖日历.json` |
| 历史数据 | `body_history.json` | `body_history.json` |

## 四、数据覆盖日历

用于追踪哪些日期已有数据，哪些缺失。

```json
{
  "last_updated": "2026-06-29",
  "date_range": {
    "start": "2026-06-23",
    "end": "2026-07-01"
  },
  "coverage": {
    "2026-06-23": {"sleep": true, "hr": true, "hrv": true, "bo": true, "stress": true},
    "2026-06-24": {"sleep": false, "hr": true, "hrv": false, "bo": false, "stress": false},
    "...": "..."
  }
}
```

## 五、历史数据合并规则

1. 新记录按日期索引合并到 `body_history.json`
2. 同一日期的新数据覆盖旧数据（假设新数据更准确）
3. 缺失字段保留为空（None）
4. 合并后更新 `数据覆盖日历.json`

## 六、扩展预留

未来版本可支持：
- 小时级记录（用于压力、血氧趋势）
- 分钟级记录（用于心率、睡眠分期）
- 运动详情记录（每次运动单独一条）
- 饮食/体重/尿酸等手动记录
