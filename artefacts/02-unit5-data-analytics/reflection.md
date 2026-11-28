---
title: "Unit 5 storage reflection"
permalink: /artefacts/02-unit5-data-analytics/reflection/
---

# Storage model reflection (~200 words)

**Dataset:** annual global temperature anomaly (tabular time series: Year, Mean)  
**Comparison:** local file storage vs cloud object storage (with a note on SQL vs NoSQL)

This dataset is a compact, structured time series—few columns, append-friendly by year, and read mostly for analytics and charts. **Local CSV/file storage** fits exploratory work well: low latency on a laptop, simple versioning in Git, and no network dependency for Pandas and Matplotlib. Its limits appear when collaborators need a single shared source of truth, when files grow into multi-gigabyte observational archives, or when automated pipelines must land daily updates.

**Cloud object storage** (e.g. S3-style buckets) is stronger for durable, shared raw and curated datasets. Objects scale cheaply, support regional replication, and integrate with batch jobs that regenerate summaries and plots. For this small annual table the cloud is optional; for enterprise climate or IoT feeds it becomes the landing zone. Relational **SQL** still suits curated analytic tables and joins to station metadata, while **NoSQL**/document stores help when raw observations arrive as irregular JSON. Given this dataset’s tidy schema and analytic use case, I would keep working copies local, publish the canonical CSV to cloud object storage for sharing, and only introduce SQL if the project grows into multi-table enterprise reporting.
