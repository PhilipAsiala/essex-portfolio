---
title: "Artefact 02 — Unit 5 data analytics and storage reflection"
permalink: /artefacts/02-unit5-data-analytics/
---

# 02 — Launch into Computing: Unit 5 data analytics

| | |
| --- | --- |
| Module | [02 — Launch into Computing]({{ "/modules/02-launch-into-computing/" | relative_url }}) |
| Form | Formative: Python analytics + storage reflection |
| Submitted | 27 November 2026 |

## What it is

Pandas/Matplotlib analysis of a public annual global temperature anomaly series (load, clean, descriptive stats, correlation, charts), plus a ~200-word reflection comparing local file storage and cloud object storage for this use case.

## How to read / run

- [RESULTS.md]({{ "/artefacts/02-unit5-data-analytics/RESULTS/" | relative_url }}) — numeric findings  
- [STORAGE_REFLECTION.md]({{ "/artefacts/02-unit5-data-analytics/reflection/" | relative_url }}) — ~200-word storage comparison  
- Charts in `output/`  
- Reproduce: `docker run --rm -v "$PWD:/work" -w /work python:3.12-slim sh -c "pip install -q -r requirements.txt && python analyze.py"`
