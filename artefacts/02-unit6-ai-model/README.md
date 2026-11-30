# Unit 6 — Implementing and Evaluating a Simple AI Model

Formative for Launch into Computing (LIC25_PCOM7E).

## Approach

Starts from the module sample (`samples/spam_classifier.py`: CountVectorizer + MultinomialNB), then scales it to the public **SMS Spam Collection** dataset with train/test split and precision/recall/F1.

## Run

```bash
docker run --rm -v "${PWD}:/work" -w /work python:3.12-slim sh -c "pip install -q -r requirements.txt && python spam_classifier.py"
```

## Results (this run)

| Metric | Value |
| --- | --- |
| Dataset rows | 5,572 (≈13.4% spam) |
| Accuracy | 0.984 |
| Spam precision | 0.958 |
| Spam recall | 0.920 |
| Spam F1 | 0.938 |

## Deliverables

| Path | Description |
| --- | --- |
| `spam_classifier.py` | Adapted model |
| `data/sms_spam_clean.csv` | Cleaned public dataset |
| `output/metrics.csv` | Metrics |
| `output/confusion_matrix.png` | Confusion matrix |
| `ANALYSIS.md` | ~300-word analysis |
| `samples/` | Original module sample code |
