from pathlib import Path
from docx import Document
from docx.shared import Inches

BASE_DIR = Path(__file__).resolve().parent
FIG_DIR = BASE_DIR / "figures"


def main() -> None:
    doc = Document()
    doc.add_heading("Assignment 1 Report", level=1)

    doc.add_heading("Student Information", level=2)
    doc.add_paragraph("Dataset name: Student Learning Analytics Dataset")
    doc.add_paragraph("Student name: Nagh Hassan Ahmed")
    doc.add_paragraph("Section: Software Engineering 4th level")

    doc.add_heading("1. Data Preparation and Modification Steps", level=2)
    points = [
        "Text values in categorical columns were standardized (major and interest).",
        "Duplicated records were identified and removed.",
        "Missing values in gpa and attendance_rate were imputed with median values.",
        "Outliers in study_hours_week were capped using IQR bounds.",
        "Three derived features were created: avg_core_grade, engagement_score, and performance_band.",
    ]
    for p in points:
        doc.add_paragraph(p, style="List Bullet")

    doc.add_heading("2. Visualizations and Rationale", level=2)
    figures = [
        ("01_gpa_distribution.png", "Histogram to assess central tendency and spread of GPA values."),
        ("02_core_grades_boxplot.png", "Boxplot to compare variability and outliers across core course grades."),
        ("03_study_vs_grade_scatter.png", "Scatter plot to inspect the relationship between study effort and performance."),
        ("04_grade_by_major_bar.png", "Bar chart to compare average core grades across majors."),
        ("05_correlation_heatmap.png", "Heatmap to summarize pairwise correlations among key numerical features."),
        ("06_performance_band_pie.png", "Pie chart to show the relative proportions of performance categories."),
    ]

    for i, (fname, desc) in enumerate(figures, 1):
        img_path = FIG_DIR / fname
        doc.add_heading(f"Figure {i}", level=3)
        doc.add_paragraph(desc)
        if img_path.exists():
            doc.add_picture(str(img_path), width=Inches(5.8))

    doc.add_heading("3. Conclusion", level=2)
    doc.add_paragraph(
        "The final prepared dataset is cleaner, more consistent, and analytically richer. "
        "It is ready for downstream data mining tasks, including classification, clustering, and recommendation modeling."
    )

    output = BASE_DIR / "Assignment_1_Report.docx"
    doc.save(output)
    print(f"Saved: {output}")


if __name__ == "__main__":
    main()
