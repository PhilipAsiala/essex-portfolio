---
title: "Unit 5 analysis results"
permalink: /artefacts/02-unit5-data-analytics/RESULTS/
---

# Analysis results (global temperature anomaly)

**Dataset:** annual global mean temperature anomaly (°C), 1850–2026 (GCAG series from [datasets/global-temp](https://github.com/datasets/global-temp)).

| Metric | Value |
| --- | --- |
| Rows (cleaned) | 177 |
| Mean | −0.054 °C |
| Median | −0.170 °C |
| Std. deviation | 0.404 °C |
| Min / Max | −0.597 / 1.169 °C |
| Correlation (Year vs Mean) | **0.849** (strong positive trend) |
| Mean before 2000 | −0.192 °C |
| Mean 2000 onward | **0.714 °C** |
| Latest (2026) | 1.042 °C |

## Charts

![Temperature anomaly trend]({{ "/artefacts/02-unit5-data-analytics/output/temp_anomaly_trend.png" | relative_url }})

![Anomaly by decade]({{ "/artefacts/02-unit5-data-analytics/output/temp_anomaly_by_decade.png" | relative_url }})
