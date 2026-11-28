"""
Unit 5 formative: Data Analytics with Python and Data Storage Reflection
Dataset: annual global land-ocean temperature anomaly (Berkeley Earth via datahub.io)
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "output"
DATA.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)

# Public annual global temperature anomaly (°C)
# Source: https://github.com/datasets/global-temp
SOURCE_URL = (
    "https://raw.githubusercontent.com/datasets/global-temp/master/data/annual.csv"
)
LOCAL_CSV = DATA / "global_temp_annual.csv"


def load_and_clean() -> pd.DataFrame:
    if not LOCAL_CSV.exists():
        df = pd.read_csv(SOURCE_URL)
        df.to_csv(LOCAL_CSV, index=False)
    else:
        df = pd.read_csv(LOCAL_CSV)

    # Expected columns: Source, Year, Mean
    df = df.rename(columns=str.strip)
    df = df.dropna(subset=["Year", "Mean"])
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")
    df["Mean"] = pd.to_numeric(df["Mean"], errors="coerce")
    df = df.dropna(subset=["Year", "Mean"])
    # Prefer GCAG series when both GCAG and GISTEMP exist for a year
    if "Source" in df.columns:
        preferred = df[df["Source"].astype(str).str.upper().eq("GCAG")]
        if not preferred.empty:
            df = preferred
    df = df.sort_values("Year").drop_duplicates(subset=["Year"], keep="last")
    df = df.reset_index(drop=True)
    return df


def analyse(df: pd.DataFrame) -> dict:
    s = df["Mean"]
    recent = df[df["Year"] >= 2000]["Mean"]
    earlier = df[df["Year"] < 2000]["Mean"]
    corr_year = df["Year"].astype(float).corr(df["Mean"])
    rolling = df.set_index("Year")["Mean"].rolling(10, min_periods=5).mean()

    summary = {
        "rows": int(len(df)),
        "year_min": int(df["Year"].min()),
        "year_max": int(df["Year"].max()),
        "mean": float(s.mean()),
        "median": float(s.median()),
        "std": float(s.std()),
        "min": float(s.min()),
        "max": float(s.max()),
        "corr_year_mean": float(corr_year),
        "mean_pre_2000": float(earlier.mean()) if len(earlier) else float("nan"),
        "mean_2000_on": float(recent.mean()) if len(recent) else float("nan"),
        "latest_year": int(df["Year"].iloc[-1]),
        "latest_mean": float(df["Mean"].iloc[-1]),
    }

    stats_path = OUT / "summary_stats.csv"
    pd.DataFrame([summary]).to_csv(stats_path, index=False)

    print("=== Basic analysis ===")
    for k, v in summary.items():
        print(f"{k}: {v}")
    print(f"Wrote {stats_path}")

    return {"summary": summary, "rolling10": rolling}


def visualise(df: pd.DataFrame, rolling10: pd.Series) -> None:
    years = df["Year"].astype(int)
    means = df["Mean"]

    # Line chart: anomaly over time + 10-year rolling mean
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(years, means, color="#1f4e79", linewidth=1.2, label="Annual mean anomaly (°C)")
    ax.plot(
        rolling10.index.astype(int),
        rolling10.values,
        color="#c45911",
        linewidth=2.0,
        label="10-year rolling mean",
    )
    ax.axhline(0, color="grey", linewidth=0.8, linestyle="--")
    ax.set_title("Global temperature anomaly over time")
    ax.set_xlabel("Year")
    ax.set_ylabel("Mean anomaly (°C)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    line_path = OUT / "temp_anomaly_trend.png"
    fig.savefig(line_path, dpi=150)
    plt.close(fig)
    print(f"Wrote {line_path}")

    # Bar chart: decade averages
    decade = (df["Year"].astype(int) // 10) * 10
    decade_means = df.assign(Decade=decade).groupby("Decade")["Mean"].mean()
    fig, ax = plt.subplots(figsize=(10, 5))
    colours = ["#5b9bd5" if v < 0 else "#c00000" for v in decade_means.values]
    ax.bar(decade_means.index.astype(str), decade_means.values, color=colours, width=0.8)
    ax.axhline(0, color="grey", linewidth=0.8, linestyle="--")
    ax.set_title("Mean temperature anomaly by decade")
    ax.set_xlabel("Decade")
    ax.set_ylabel("Mean anomaly (°C)")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    bar_path = OUT / "temp_anomaly_by_decade.png"
    fig.savefig(bar_path, dpi=150)
    plt.close(fig)
    print(f"Wrote {bar_path}")


def main() -> None:
    df = load_and_clean()
    cleaned_path = DATA / "global_temp_annual_clean.csv"
    df.to_csv(cleaned_path, index=False)
    print(f"Cleaned rows: {len(df)} -> {cleaned_path}")
    result = analyse(df)
    visualise(df, result["rolling10"])


if __name__ == "__main__":
    main()
