import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)

BASE_DIR = Path(__file__).resolve().parent
FIG_DIR = BASE_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def make_raw_dataset(n: int = 260) -> pd.DataFrame:
    majors = ["Data Science", "Computer Science", "Business", "Engineering", "Information Systems"]
    interests = ["AI", "Web", "Cybersecurity", "Analytics", "Cloud"]

    data = pd.DataFrame(
        {
            "student_id": np.arange(1001, 1001 + n),
            "major": np.random.choice(majors, size=n, p=[0.26, 0.24, 0.18, 0.17, 0.15]),
            "interest": np.random.choice(interests, size=n),
            "gpa": np.clip(np.random.normal(2.85, 0.55, size=n), 1.0, 4.0),
            "attendance_rate": np.clip(np.random.normal(82, 12, size=n), 35, 100),
            "study_hours_week": np.clip(np.random.normal(12, 5, size=n), 1, 35),
            "completed_courses": np.clip(np.random.poisson(9, size=n), 0, 25),
            "python_grade": np.clip(np.random.normal(74, 13, size=n), 20, 100),
            "db_grade": np.clip(np.random.normal(71, 14, size=n), 20, 100),
            "data_mining_grade": np.clip(np.random.normal(69, 15, size=n), 15, 100),
        }
    )

    # Inject missing values to simulate realistic data issues.
    missing_gpa = np.random.choice(data.index, size=14, replace=False)
    missing_attendance = np.random.choice(data.index, size=12, replace=False)
    data.loc[missing_gpa, "gpa"] = np.nan
    data.loc[missing_attendance, "attendance_rate"] = np.nan

    # Inject duplicated rows.
    duplicate_rows = data.sample(8, random_state=RANDOM_SEED)
    data = pd.concat([data, duplicate_rows], ignore_index=True)

    # Inject outliers.
    outlier_idx = np.random.choice(data.index, size=5, replace=False)
    data.loc[outlier_idx, "study_hours_week"] = data.loc[outlier_idx, "study_hours_week"] * 2.7

    return data


def clean_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    metrics = {}

    metrics["initial_rows"] = len(df)
    metrics["initial_duplicates"] = int(df.duplicated().sum())
    metrics["initial_missing"] = df.isna().sum().to_dict()

    cleaned = df.copy()

    # Standardize textual values.
    cleaned["major"] = cleaned["major"].str.strip().str.title()
    cleaned["interest"] = cleaned["interest"].str.strip().str.title()

    # Remove duplicated records.
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    # Impute missing values using robust statistics.
    cleaned["gpa"] = cleaned["gpa"].fillna(cleaned["gpa"].median())
    cleaned["attendance_rate"] = cleaned["attendance_rate"].fillna(cleaned["attendance_rate"].median())

    # Handle outliers in study hours using IQR capping.
    q1 = cleaned["study_hours_week"].quantile(0.25)
    q3 = cleaned["study_hours_week"].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    cleaned["study_hours_week"] = cleaned["study_hours_week"].clip(lower=lower, upper=upper)

    # Create derived attributes.
    cleaned["avg_core_grade"] = cleaned[["python_grade", "db_grade", "data_mining_grade"]].mean(axis=1)
    cleaned["engagement_score"] = (
        0.35 * cleaned["attendance_rate"]
        + 0.25 * cleaned["study_hours_week"] * 3
        + 0.40 * cleaned["completed_courses"] * 4
    )
    cleaned["performance_band"] = pd.cut(
        cleaned["avg_core_grade"],
        bins=[0, 60, 75, 100],
        labels=["Needs Support", "Good", "Excellent"],
        include_lowest=True,
    )

    metrics["final_rows"] = len(cleaned)
    metrics["final_missing"] = cleaned.isna().sum().to_dict()
    metrics["study_hours_cap_range"] = {"lower": float(lower), "upper": float(upper)}

    return cleaned, metrics


def generate_figures(df: pd.DataFrame) -> list[tuple[str, str]]:
    sns.set_theme(style="whitegrid")
    figures_info = []

    plt.figure(figsize=(8, 5))
    sns.histplot(df["gpa"], bins=20, kde=True, color="#2a9d8f")
    plt.title("Distribution of GPA")
    plt.xlabel("GPA")
    plt.ylabel("Count")
    path = FIG_DIR / "01_gpa_distribution.png"
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
    figures_info.append((path.name, "Histogram to evaluate central tendency and spread of GPA values."))

    plt.figure(figsize=(9, 5))
    sns.boxplot(data=df[["python_grade", "db_grade", "data_mining_grade"]], palette="Set2")
    plt.title("Grade Dispersion Across Core Courses")
    plt.ylabel("Grade")
    path = FIG_DIR / "02_core_grades_boxplot.png"
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
    figures_info.append((path.name, "Boxplot to compare variability and potential outliers across course grades."))

    plt.figure(figsize=(7, 5))
    sns.scatterplot(
        data=df,
        x="study_hours_week",
        y="avg_core_grade",
        hue="performance_band",
        palette="viridis",
        alpha=0.8,
    )
    plt.title("Study Hours vs. Average Core Grade")
    plt.xlabel("Study Hours per Week")
    plt.ylabel("Average Core Grade")
    path = FIG_DIR / "03_study_vs_grade_scatter.png"
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
    figures_info.append((path.name, "Scatter plot to inspect the relationship between effort and performance."))

    plt.figure(figsize=(8, 5))
    major_order = df.groupby("major")["avg_core_grade"].mean().sort_values(ascending=False).index
    sns.barplot(
        data=df,
        x="major",
        y="avg_core_grade",
        order=major_order,
        hue="major",
        palette="mako",
        legend=False,
    )
    plt.title("Average Core Grade by Major")
    plt.xlabel("Major")
    plt.ylabel("Average Core Grade")
    plt.xticks(rotation=15)
    path = FIG_DIR / "04_grade_by_major_bar.png"
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
    figures_info.append((path.name, "Bar chart to compare average academic performance across majors."))

    plt.figure(figsize=(8, 6))
    corr_cols = ["gpa", "attendance_rate", "study_hours_week", "completed_courses", "avg_core_grade", "engagement_score"]
    sns.heatmap(df[corr_cols].corr(), annot=True, fmt=".2f", cmap="YlGnBu", square=True)
    plt.title("Correlation Matrix of Key Numeric Features")
    path = FIG_DIR / "05_correlation_heatmap.png"
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
    figures_info.append((path.name, "Heatmap to identify linear relationships among major numeric variables."))

    plt.figure(figsize=(8, 5))
    perf_counts = df["performance_band"].value_counts().sort_index()
    plt.pie(perf_counts.values, labels=perf_counts.index, autopct="%1.1f%%", startangle=130, colors=sns.color_palette("Set3"))
    plt.title("Distribution of Performance Bands")
    path = FIG_DIR / "06_performance_band_pie.png"
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()
    figures_info.append((path.name, "Pie chart to summarize the proportion of students by performance category."))

    return figures_info


def write_modification_summary(metrics: dict, fig_info: list[tuple[str, str]]) -> None:
    lines = []
    lines.append("# Data Preparation Summary")
    lines.append("")
    lines.append("## Dataset")
    lines.append("- Dataset name: Student Learning Analytics Dataset (synthetic educational dataset)")
    lines.append(f"- Initial rows: {metrics['initial_rows']}")
    lines.append(f"- Final rows after cleaning: {metrics['final_rows']}")
    lines.append("")
    lines.append("## Modifications Applied")
    lines.append(f"- Removed duplicated rows: {metrics['initial_duplicates']}")
    lines.append("- Standardized text values in `major` and `interest` using trim + title casing.")
    lines.append(f"- Imputed missing values in `gpa`: {metrics['initial_missing'].get('gpa', 0)} rows (median imputation).")
    lines.append(f"- Imputed missing values in `attendance_rate`: {metrics['initial_missing'].get('attendance_rate', 0)} rows (median imputation).")
    lines.append(
        "- Capped outliers in `study_hours_week` using IQR rule with bounds "
        f"[{metrics['study_hours_cap_range']['lower']:.2f}, {metrics['study_hours_cap_range']['upper']:.2f}]."
    )
    lines.append("- Added derived features: `avg_core_grade`, `engagement_score`, and `performance_band`.")
    lines.append("")
    lines.append("## Visualizations")
    for i, (name, desc) in enumerate(fig_info, 1):
        lines.append(f"- Figure {i}: {name} -> {desc}")

    (BASE_DIR / "modification_summary.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    raw = make_raw_dataset()
    raw_path = BASE_DIR / "student_learning_raw.csv"
    raw.to_csv(raw_path, index=False)

    cleaned, metrics = clean_dataset(raw)
    cleaned_path = BASE_DIR / "student_learning_cleaned.csv"
    cleaned.to_csv(cleaned_path, index=False)

    fig_info = generate_figures(cleaned)
    write_modification_summary(metrics, fig_info)

    print(f"Saved raw dataset: {raw_path}")
    print(f"Saved cleaned dataset: {cleaned_path}")
    print(f"Saved figures: {len(fig_info)} files in {FIG_DIR}")


if __name__ == "__main__":
    main()
