# Unit 5 — Data Analytics with Python and Data Storage Reflection

Formative activity for Launch into Computing (LIC25_PCOM7E).

## What this does

1. Downloads a public annual global temperature anomaly dataset  
2. Cleans it with **Pandas**  
3. Computes mean/median/spread, year–anomaly correlation, and pre/post-2000 means  
4. Writes **Matplotlib** charts (trend line + decade bars) to `output/`  
5. Includes a ~200-word storage reflection in `STORAGE_REFLECTION.md`

## Run (Docker)

```bash
docker run --rm -v "${PWD}:/work" -w /work python:3.12-slim bash -c "pip install -q -r requirements.txt && python analyze.py"
```

## Outputs

| Path | Description |
| --- | --- |
| `data/global_temp_annual.csv` | Downloaded source |
| `data/global_temp_annual_clean.csv` | Cleaned series |
| `output/summary_stats.csv` | Numeric summary |
| `output/temp_anomaly_trend.png` | Line chart |
| `output/temp_anomaly_by_decade.png` | Bar chart |
| `STORAGE_REFLECTION.md` | SQL/local vs cloud/NoSQL reflection |
