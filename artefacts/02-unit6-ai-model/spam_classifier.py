"""
Unit 6 formative: Implementing and Evaluating a Simple AI Model

Adapts the module sample (CountVectorizer + MultinomialNB) to a public
SMS Spam Collection dataset with a proper train/test evaluation.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    classification_report,
    precision_recall_fscore_support,
)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "output"
DATA.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)

# Public SMS Spam Collection (UCI / commonly mirrored)
# Columns after clean: label (ham/spam), text
SOURCE_URL = (
    "https://raw.githubusercontent.com/mohitgupta-omg/"
    "Kaggle-SMS-Spam-Collection-Dataset-/master/spam.csv"
)
LOCAL_CSV = DATA / "sms_spam.csv"


def load_dataset() -> pd.DataFrame:
    if LOCAL_CSV.exists():
        df = pd.read_csv(LOCAL_CSV, encoding="latin-1")
    else:
        df = pd.read_csv(SOURCE_URL, encoding="latin-1")
        df.to_csv(LOCAL_CSV, index=False)

    # Typical columns: v1, v2, Unnamed...
    if {"v1", "v2"}.issubset(df.columns):
        df = df[["v1", "v2"]].rename(columns={"v1": "label", "v2": "text"})
    elif {"label", "text"}.issubset(df.columns):
        df = df[["label", "text"]]
    else:
        raise ValueError(f"Unexpected columns: {list(df.columns)}")

    df["label"] = df["label"].astype(str).str.strip().str.lower()
    df["text"] = df["text"].astype(str).str.strip()
    df = df.dropna(subset=["label", "text"])
    df = df[df["label"].isin(["ham", "spam"])]
    df["y"] = (df["label"] == "spam").astype(int)
    return df.reset_index(drop=True)


def train_and_evaluate(df: pd.DataFrame) -> dict:
    X_train, X_test, y_train, y_test = train_test_split(
        df["text"],
        df["y"],
        test_size=0.2,
        random_state=42,
        stratify=df["y"],
    )

    # Same core pattern as the module sample, scaled to a real dataset
    model = Pipeline(
        [
            ("vectorizer", CountVectorizer(stop_words="english")),
            ("classifier", MultinomialNB()),
        ]
    )
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_test, y_pred, average="binary", pos_label=1, zero_division=0
    )
    report = classification_report(
        y_test, y_pred, target_names=["ham", "spam"], zero_division=0
    )

    metrics = {
        "rows": int(len(df)),
        "spam_rate": float(df["y"].mean()),
        "train_size": int(len(X_train)),
        "test_size": int(len(X_test)),
        "accuracy": float(accuracy),
        "precision_spam": float(precision),
        "recall_spam": float(recall),
        "f1_spam": float(f1),
    }
    pd.DataFrame([metrics]).to_csv(OUT / "metrics.csv", index=False)
    (OUT / "classification_report.txt").write_text(report, encoding="utf-8")

    fig, ax = plt.subplots(figsize=(5, 4))
    ConfusionMatrixDisplay.from_predictions(
        y_test, y_pred, display_labels=["ham", "spam"], ax=ax, colorbar=False
    )
    ax.set_title("SMS spam classifier — confusion matrix")
    fig.tight_layout()
    fig.savefig(OUT / "confusion_matrix.png", dpi=150)
    plt.close(fig)

    # Quick sanity checks (like the sample's single prediction)
    demos = [
        "Win a free prize now!!!",
        "Can we reschedule lunch tomorrow?",
    ]
    demo_pred = model.predict(demos)

    print("=== Dataset ===")
    print(f"rows={metrics['rows']} spam_rate={metrics['spam_rate']:.3f}")
    print("=== Metrics (spam = positive class) ===")
    for k in ("accuracy", "precision_spam", "recall_spam", "f1_spam"):
        print(f"{k}: {metrics[k]:.4f}")
    print("\nClassification report:\n" + report)
    print("Demo predictions:")
    for text, pred in zip(demos, demo_pred):
        print(f"  [{('Spam' if pred == 1 else 'Ham')}] {text}")

    return metrics


def main() -> None:
    df = load_dataset()
    clean_path = DATA / "sms_spam_clean.csv"
    df.to_csv(clean_path, index=False)
    print(f"Wrote cleaned data -> {clean_path}")
    train_and_evaluate(df)


if __name__ == "__main__":
    main()
