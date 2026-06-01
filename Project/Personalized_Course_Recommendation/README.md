# Personalized Course Recommendation Project

## Overview

This project implements a hybrid recommendation system that suggests personalized courses for students based on:

- academic profile (GPA, attendance, study behavior),
- domain interests,
- completed course history,
- and collaborative patterns from similar students.

The implementation aligns with the course project idea: **Personalized Course Recommendation Application**.

## Algorithms and Approach

The recommendation engine combines three components:

1. Content-based scoring

- Uses primary and secondary interests.
- Uses student domain-level performance from historical grades.

1. Collaborative filtering

- Builds a student-course binary matrix from completed courses.
- Uses cosine similarity to identify nearest neighbors.
- Aggregates candidate course preferences from similar students.

1. Association-inspired scoring

- Measures co-occurrence strength between completed courses and candidate courses.
- Adds sequence-like behavioral support.

Final ranking uses a weighted hybrid score:

- 45% content-based
- 35% collaborative filtering
- 15% association patterns
- 5% popularity prior

## Project Structure

```text
Personalized_Course_Recommendation/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── courses.csv
│   ├── students.csv
│   └── enrollments.csv
└── src/
    ├── generate_data.py
    ├── recommender.py
    └── evaluate.py
```

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

1. Generate synthetic dataset:

```bash
python src/generate_data.py
```

1. Run evaluation:

```bash
python src/evaluate.py
```

1. Launch Streamlit app:

```bash
streamlit run app.py
```

## Output

- Personalized top-k course recommendations per student.
- Score decomposition for explainability.
- Evaluation metric: Hit Rate@K.

## Notes

- The data is synthetic and designed for educational demonstration.
- The architecture can be directly extended to real university data.
