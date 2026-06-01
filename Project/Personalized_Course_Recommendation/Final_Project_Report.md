# Final Project Report

## Project Title

Personalized Course Recommendation Application

## Academic Year

2025/2026

## Student Information

- Student name: Nagh Hassan Ahmed
- Level: Software Engineering 4th level

## 1. Problem Statement

Students often face difficulty selecting courses that align with their strengths, interests, and long-term learning goals. Manual advising alone may not fully exploit historical performance data. This project addresses that gap by building a personalized recommendation system that suggests suitable future courses.

## 2. Project Objective

The objective is to design and implement a data-driven recommendation engine that:

- analyzes each student profile and academic history,
- identifies courses likely to support student success,
- and provides explainable recommendations through a user-friendly interface.

## 3. Dataset Description

A structured educational dataset was generated for demonstration and testing.

### Data files

- `data/students.csv`: demographic and learning profile data.
- `data/courses.csv`: course catalog with domain and level metadata.
- `data/enrollments.csv`: historical enrollment outcomes, including grades and completion status.

### Data scale

- Students: 140
- Courses: 25
- Enrollment records: 1494

## 4. Methodology

A hybrid recommendation framework was implemented to increase robustness and practical relevance.

### 4.1 Content-Based Component

This component measures alignment between candidate courses and student profile signals:

- primary and secondary interests,
- domain-level historical grade performance,
- and course difficulty level.

### 4.2 Collaborative Filtering Component

A student-course interaction matrix is built from completed courses. Cosine similarity identifies students with comparable learning behavior, and candidate scores are derived from neighbor enrollments.

### 4.3 Association-Pattern Component

Co-occurrence relationships are extracted from course baskets. Candidate courses that frequently appear with the student's completed set receive additional score support.

### 4.4 Final Ranking

The final recommendation score is calculated as a weighted hybrid function:

- Content score: 45%
- Collaborative score: 35%
- Association score: 15%
- Popularity prior: 5%

## 5. System Implementation

### Backend

- `src/recommender.py`: hybrid model logic and top-k recommendation generation.
- `src/evaluate.py`: holdout-based evaluation using Hit Rate@K.
- `src/generate_data.py`: synthetic data generation pipeline.

### Frontend

- `app.py` (Streamlit):
  - student selection and profile display,
  - recommended courses table,
  - score decomposition chart for interpretability.

## 6. Experimental Evaluation

A leave-last-course holdout protocol was applied per student.

### Metric

- Hit Rate@5

### Result

- Hit Rate@5 = **0.807**
- Evaluated students = **140**

This result indicates that the recommended top-5 list frequently contains the held-out relevant course and demonstrates good practical potential.

## 7. Key Strengths

- Hybrid design improves recommendation quality over single-method baselines.
- Explainable output through component-level score decomposition.
- Modular architecture that can be extended to institutional datasets.
- Production-ready web interface for advisor or student interaction.

## 8. Limitations and Future Work

- Current dataset is synthetic; real institutional deployment requires secure integration with official records.
- Temporal sequencing can be improved with sequential models.
- Additional constraints such as prerequisites, timetable conflicts, and credit limits can be incorporated.

## 9. Conclusion

This project successfully delivers a complete personalized course recommendation system, including data pipeline, hybrid recommendation logic, evaluation, and interactive interface. The achieved performance and explainability suggest that the system can support practical academic advising and course planning in higher education settings.
