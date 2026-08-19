"""
Student Performance Dataset Generator
======================================
Generates a realistic synthetic student dataset (500 records) with
controlled correlations between attendance, study hours and final scores.
Injects ~1% null values for data-cleaning demonstration.
"""

import os
import numpy as np
import pandas as pd

# ── Configuration ────────────────────────────────────────────────────────────
SEED = 42
N_STUDENTS = 500
NULL_FRACTION = 0.01  # ~1 % null injection

PARENTAL_EDUCATION_LEVELS = [
    "some high school",
    "high school",
    "some college",
    "associate's degree",
    "bachelor's degree",
    "master's degree",
]
EDUCATION_WEIGHT = {
    "some high school": 0,
    "high school": 2,
    "some college": 4,
    "associate's degree": 6,
    "bachelor's degree": 8,
    "master's degree": 10,
}
GENDERS = ["male", "female"]
TEST_PREP = ["none", "completed"]

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "student_data.csv")


def generate_dataset() -> pd.DataFrame:
    """Create a realistic student-performance DataFrame."""
    rng = np.random.default_rng(SEED)

    # ── Demographic features ─────────────────────────────────────────────
    student_ids = [f"STU{str(i).zfill(4)}" for i in range(1, N_STUDENTS + 1)]
    genders = rng.choice(GENDERS, size=N_STUDENTS)
    parental_edu = rng.choice(
        PARENTAL_EDUCATION_LEVELS,
        size=N_STUDENTS,
        p=[0.10, 0.20, 0.25, 0.20, 0.15, 0.10],
    )
    test_prep = rng.choice(TEST_PREP, size=N_STUDENTS, p=[0.60, 0.40])

    # ── Behavioural features ─────────────────────────────────────────────
    attendance = rng.normal(loc=75, scale=12, size=N_STUDENTS).clip(30, 100)
    study_hours = rng.normal(loc=12, scale=5, size=N_STUDENTS).clip(1, 35)

    # ── Final score (mathematically correlated) ──────────────────────────
    # Score = base + attendance_contrib + study_contrib + education_bonus
    #       + test_prep_bonus + noise
    edu_bonus = np.array([EDUCATION_WEIGHT[e] for e in parental_edu])
    prep_bonus = np.where(np.array(test_prep) == "completed", 5, 0)

    final_score = (
        20
        + 0.35 * attendance
        + 1.2 * study_hours
        + edu_bonus
        + prep_bonus
        + rng.normal(0, 4, size=N_STUDENTS)
    )
    final_score = np.round(final_score.clip(0, 100), 1)

    df = pd.DataFrame(
        {
            "student_id": student_ids,
            "gender": genders,
            "parental_education": parental_edu,
            "test_preparation": test_prep,
            "attendance_percentage": np.round(attendance, 1),
            "study_hours_per_week": np.round(study_hours, 1),
            "final_score": final_score,
        }
    )

    # ── Inject ~1 % nulls across numeric columns ────────────────────────
    numeric_cols = ["attendance_percentage", "study_hours_per_week", "final_score"]
    n_nulls = max(1, int(N_STUDENTS * len(numeric_cols) * NULL_FRACTION))
    for _ in range(n_nulls):
        row = rng.integers(0, N_STUDENTS)
        col = rng.choice(numeric_cols)
        df.at[row, col] = np.nan

    return df


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = generate_dataset()
    df.to_csv(OUTPUT_FILE, index=False)

    # ── Summary statistics ───────────────────────────────────────────────
    print("=" * 60)
    print("  DATASET GENERATION COMPLETE")
    print("=" * 60)
    print(f"  Records  : {len(df)}")
    print(f"  Columns  : {list(df.columns)}")
    print(f"  Nulls    : {df.isnull().sum().sum()} total across all columns")
    print(f"  Saved to : {OUTPUT_FILE}")
    print("=" * 60)
    print(df.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
