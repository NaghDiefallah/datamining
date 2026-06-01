# Assignment 1 Report

## Student Information

- Dataset name: Student Learning Analytics Dataset
- Student name: Nagh Hassan Ahmed
- Section: Software Engineering 4th level

## 1. Data Preparation and Modification Steps

The dataset was prepared through a structured preprocessing workflow to improve data quality and analytical reliability. The following modifications were applied:

1. Text values in categorical columns were standardized.

- Columns `major` and `interest` were cleaned by trimming white spaces and applying title-case formatting.
- This step reduced category fragmentation caused by inconsistent formatting.

1. Duplicate observations were removed.

- Repeated records were detected using full-row matching and deleted.
- This prevented inflated frequencies and biased distribution estimates.

1. Missing values were handled with robust imputation.

- Missing values in `gpa` and `attendance_rate` were replaced with their median values.
- Median imputation was selected to reduce sensitivity to skewed values and outliers.

1. Outlier values were treated using the IQR method.

- The column `study_hours_week` was capped using lower and upper IQR bounds.
- This preserved all observations while reducing the impact of extreme values.

1. New analytical features were engineered.

- `avg_core_grade`: mean of `python_grade`, `db_grade`, and `data_mining_grade`.
- `engagement_score`: composite score combining attendance, study hours, and completed courses.
- `performance_band`: categorical performance label (`Needs Support`, `Good`, `Excellent`) based on `avg_core_grade`.

## 2. Visualizations and Rationale

### Figure 1: Distribution of GPA

![Figure 1](figures/01_gpa_distribution.png)
This histogram was used to assess the central tendency and spread of GPA values, as well as the approximate distribution shape.

### Figure 2: Grade Dispersion Across Core Courses

![Figure 2](figures/02_core_grades_boxplot.png)
This boxplot was selected to compare course-level variability and identify potential outliers in grade distributions.

### Figure 3: Study Hours vs. Average Core Grade

![Figure 3](figures/03_study_vs_grade_scatter.png)
This scatter plot was used to evaluate the relationship between weekly effort and academic performance.

### Figure 4: Average Core Grade by Major

![Figure 4](figures/04_grade_by_major_bar.png)
This bar chart supports inter-group comparison and highlights relative performance differences across majors.

### Figure 5: Correlation Matrix of Key Numeric Features

![Figure 5](figures/05_correlation_heatmap.png)
This heatmap summarizes pairwise linear relationships and helps identify features with strong or weak association.

### Figure 6: Distribution of Performance Bands

![Figure 6](figures/06_performance_band_pie.png)
This pie chart provides a concise representation of class proportions within performance categories.

## 3. Conclusion

The preprocessing pipeline significantly improved dataset consistency, reduced noise, and introduced meaningful derived features. The visual analysis indicates interpretable relationships among engagement, attendance, study behavior, and course outcomes. The final prepared dataset is suitable for downstream data mining tasks such as clustering, classification, and recommendation modeling.
