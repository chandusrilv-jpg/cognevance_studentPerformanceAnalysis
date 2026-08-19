"""
Student Performance – Exploratory Data Analysis & Visualization
================================================================
• Loads raw CSV, cleans missing values (median/mean imputation).
• Computes Pearson correlation between attendance and final scores.
• Generates 4 publication-quality plots (300 DPI) saved to visualizations/.
• Exports the cleaned dataset to data/student_data_cleaned.csv.
"""

import os
import sys
import warnings

import matplotlib
matplotlib.use("Agg")  # non-interactive backend

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

warnings.filterwarnings("ignore", category=FutureWarning)

# ── Paths ────────────────────────────────────────────────────────────────────
ROOT = os.path.dirname(os.path.dirname(__file__))
DATA_RAW = os.path.join(ROOT, "data", "student_data.csv")
DATA_CLEAN = os.path.join(ROOT, "data", "student_data_cleaned.csv")
VIZ_DIR = os.path.join(ROOT, "visualizations")

DPI = 300
PALETTE = {
    "primary": "#4361EE",
    "secondary": "#7209B7",
    "accent": "#F72585",
    "bg": "#F8F9FA",
    "grid": "#E9ECEF",
}


# ══════════════════════════════════════════════════════════════════════════════
# 1.  DATA LOADING & CLEANING
# ══════════════════════════════════════════════════════════════════════════════
def load_and_clean(path: str) -> pd.DataFrame:
    """Load CSV and impute missing numeric values with column median."""
    df = pd.read_csv(path)
    print("\n-- Missing values BEFORE cleaning --")
    print(df.isnull().sum())

    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        median_val = df[col].median()
        n_filled = df[col].isnull().sum()
        df[col] = df[col].fillna(median_val)
        if n_filled:
            print(f"  > Filled {n_filled} nulls in '{col}' with median = {median_val}")

    print("\n-- Missing values AFTER cleaning --")
    print(df.isnull().sum())
    return df


# ══════════════════════════════════════════════════════════════════════════════
# 2.  STATISTICAL ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
def pearson_analysis(df: pd.DataFrame) -> tuple:
    """Return Pearson r and p-value for attendance vs final_score."""
    r, p = stats.pearsonr(df["attendance_percentage"], df["final_score"])
    print(f"\n-- Pearson Correlation --")
    print(f"  r = {r:.4f}   p = {p:.2e}")
    return r, p


# ══════════════════════════════════════════════════════════════════════════════
# 3.  VISUALIZATIONS
# ══════════════════════════════════════════════════════════════════════════════
def _style(ax: plt.Axes, title: str) -> None:
    """Apply consistent styling to axes."""
    ax.set_facecolor(PALETTE["bg"])
    ax.grid(True, color=PALETTE["grid"], linewidth=0.5, alpha=0.7)
    ax.set_title(title, fontsize=14, fontweight="bold", pad=12)
    for spine in ax.spines.values():
        spine.set_visible(False)


def plot_score_distribution(df: pd.DataFrame, save_path: str) -> None:
    """Histogram + KDE with mean line."""
    fig, ax = plt.subplots(figsize=(10, 6))
    _style(ax, "Distribution of Final Scores")

    sns.histplot(
        df["final_score"], bins=30, kde=True, color=PALETTE["primary"],
        edgecolor="white", linewidth=0.6, ax=ax, stat="density", alpha=0.75,
    )
    mean_val = df["final_score"].mean()
    ax.axvline(mean_val, color=PALETTE["accent"], linewidth=2, linestyle="--",
               label=f"Mean = {mean_val:.1f}")
    ax.set_xlabel("Final Score", fontsize=12)
    ax.set_ylabel("Density", fontsize=12)
    ax.legend(fontsize=11, frameon=False)
    fig.tight_layout()
    fig.savefig(save_path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  [OK] Saved {os.path.basename(save_path)}")


def plot_attendance_vs_score(df: pd.DataFrame, save_path: str) -> None:
    """Scatter plot with OLS regression line."""
    fig, ax = plt.subplots(figsize=(10, 6))
    _style(ax, "Attendance vs Final Score (OLS Regression)")

    ax.scatter(
        df["attendance_percentage"], df["final_score"],
        c=PALETTE["primary"], alpha=0.45, s=30, edgecolors="white", linewidth=0.3,
    )

    # OLS regression line
    slope, intercept, *_ = stats.linregress(
        df["attendance_percentage"], df["final_score"]
    )
    x_range = np.linspace(df["attendance_percentage"].min(),
                          df["attendance_percentage"].max(), 200)
    ax.plot(x_range, intercept + slope * x_range, color=PALETTE["accent"],
            linewidth=2.5, label=f"OLS: y = {slope:.2f}x + {intercept:.2f}")

    ax.set_xlabel("Attendance (%)", fontsize=12)
    ax.set_ylabel("Final Score", fontsize=12)
    ax.legend(fontsize=11, frameon=False)
    fig.tight_layout()
    fig.savefig(save_path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  [OK] Saved {os.path.basename(save_path)}")


def plot_parental_education_impact(df: pd.DataFrame, save_path: str) -> None:
    """Bar chart – average score by parental education level."""
    edu_order = [
        "some high school", "high school", "some college",
        "associate's degree", "bachelor's degree", "master's degree",
    ]
    means = (
        df.groupby("parental_education")["final_score"]
        .mean()
        .reindex(edu_order)
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    _style(ax, "Average Final Score by Parental Education Level")

    colors = sns.color_palette("viridis", len(edu_order))
    bars = ax.bar(range(len(means)), means.values, color=colors,
                  edgecolor="white", linewidth=0.8, width=0.65)

    for bar, val in zip(bars, means.values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                f"{val:.1f}", ha="center", va="bottom", fontsize=10,
                fontweight="bold")

    ax.set_xticks(range(len(edu_order)))
    ax.set_xticklabels([e.title() for e in edu_order], rotation=25, ha="right",
                       fontsize=10)
    ax.set_ylabel("Average Final Score", fontsize=12)
    fig.tight_layout()
    fig.savefig(save_path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  [OK] Saved {os.path.basename(save_path)}")


def plot_grade_distribution_pie(df: pd.DataFrame, save_path: str) -> None:
    """Pie chart – grade categories: Fail, Pass, Good, Excellent."""
    bins = [0, 40, 60, 80, 100]
    labels = ["Fail (<40)", "Pass (40–60)", "Good (60–80)", "Excellent (80–100)"]
    df["grade"] = pd.cut(df["final_score"], bins=bins, labels=labels,
                         include_lowest=True)
    counts = df["grade"].value_counts().reindex(labels)

    pie_colors = ["#EF476F", "#FFD166", "#06D6A0", "#118AB2"]

    fig, ax = plt.subplots(figsize=(8, 8))
    wedges, texts, autotexts = ax.pie(
        counts.values, labels=labels, autopct="%1.1f%%",
        colors=pie_colors, startangle=140, pctdistance=0.78,
        wedgeprops=dict(edgecolor="white", linewidth=2),
    )
    for t in autotexts:
        t.set_fontsize(11)
        t.set_fontweight("bold")
    for t in texts:
        t.set_fontsize(10)

    ax.set_title("Grade Distribution", fontsize=14, fontweight="bold", pad=20)
    fig.tight_layout()
    fig.savefig(save_path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  [OK] Saved {os.path.basename(save_path)}")


# ══════════════════════════════════════════════════════════════════════════════
# 4.  MAIN PIPELINE
# ══════════════════════════════════════════════════════════════════════════════
def main() -> None:
    if not os.path.exists(DATA_RAW):
        print(f"ERROR: Raw data not found at {DATA_RAW}")
        print("       Run `python src/generate_dataset.py` first.")
        sys.exit(1)

    os.makedirs(VIZ_DIR, exist_ok=True)

    print("=" * 60)
    print("  STUDENT PERFORMANCE – EDA & VISUALIZATION PIPELINE")
    print("=" * 60)

    # Step 1: Load & clean
    df = load_and_clean(DATA_RAW)

    # Step 2: Statistical analysis
    r, p = pearson_analysis(df)

    # Step 3: Visualizations
    print("\n-- Generating visualizations --")
    plot_score_distribution(df, os.path.join(VIZ_DIR, "01_score_distribution.png"))
    plot_attendance_vs_score(df, os.path.join(VIZ_DIR, "02_attendance_vs_score.png"))
    plot_parental_education_impact(df, os.path.join(VIZ_DIR, "03_parental_education_impact.png"))
    plot_grade_distribution_pie(df, os.path.join(VIZ_DIR, "04_grade_distribution_pie.png"))

    # Step 4: Export cleaned data
    # Drop the temporary 'grade' column before export
    df_export = df.drop(columns=["grade"], errors="ignore")
    df_export.to_csv(DATA_CLEAN, index=False)
    print(f"\n  [OK] Cleaned data saved to {DATA_CLEAN}")

    print("\n" + "=" * 60)
    print("  PIPELINE COMPLETE - All artifacts generated successfully.")
    print("=" * 60)


if __name__ == "__main__":
    main()
