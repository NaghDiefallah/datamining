# Data Preparation Summary

## Dataset
- Dataset name: Student Learning Analytics Dataset (synthetic educational dataset)
- Initial rows: 268
- Final rows after cleaning: 260

## Modifications Applied
- Removed duplicated rows: 8
- Standardized text values in `major` and `interest` using trim + title casing.
- Imputed missing values in `gpa`: 16 rows (median imputation).
- Imputed missing values in `attendance_rate`: 12 rows (median imputation).
- Capped outliers in `study_hours_week` using IQR rule with bounds [-1.89, 27.26].
- Added derived features: `avg_core_grade`, `engagement_score`, and `performance_band`.

## Visualizations
- Figure 1: 01_gpa_distribution.png -> Histogram to evaluate central tendency and spread of GPA values.
- Figure 2: 02_core_grades_boxplot.png -> Boxplot to compare variability and potential outliers across course grades.
- Figure 3: 03_study_vs_grade_scatter.png -> Scatter plot to inspect the relationship between effort and performance.
- Figure 4: 04_grade_by_major_bar.png -> Bar chart to compare average academic performance across majors.
- Figure 5: 05_correlation_heatmap.png -> Heatmap to identify linear relationships among major numeric variables.
- Figure 6: 06_performance_band_pie.png -> Pie chart to summarize the proportion of students by performance category.