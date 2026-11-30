---
title: "Artefact 02 — Unit 6 simple AI model"
permalink: /artefacts/02-unit6-ai-model/
---

# 02 — Launch into Computing: Unit 6 AI model

| | |
| --- | --- |
| Module | [02 — Launch into Computing]({{ "/modules/02-launch-into-computing/" | relative_url }}) |
| Form | Formative: Implementing and Evaluating a Simple AI Model |
| Submitted | 30 November 2026 |

## What it is

SMS spam classifier adapted from the module sample (`CountVectorizer` + `MultinomialNB`) and trained on the public SMS Spam Collection. Includes metrics (accuracy/precision/recall/F1), confusion matrix, and a ~300-word analysis covering the problem, results, and ethics.

## Results (this submission)

| Metric | Value |
| --- | --- |
| Accuracy | 0.984 |
| Spam precision | 0.958 |
| Spam recall | 0.920 |
| Spam F1 | 0.938 |

## How to read / run

- [ANALYSIS.md]({{ "/artefacts/02-unit6-ai-model/analysis/" | relative_url }}) — ~300-word write-up  
- Charts/metrics in `output/`  
- Reproduce: `docker run --rm -v "$PWD:/work" -w /work python:3.12-slim sh -c "pip install -q -r requirements.txt && python spam_classifier.py"`
