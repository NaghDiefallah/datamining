from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd


RANDOM_SEED = 42
rng = np.random.default_rng(RANDOM_SEED)

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


@dataclass
class Course:
    code: str
    title: str
    domain: str
    level: int
    credits: int


def build_course_catalog() -> pd.DataFrame:
    courses = [
        Course("CS101", "Introduction to Programming", "programming", 1, 3),
        Course("CS102", "Data Structures", "programming", 2, 3),
        Course("CS103", "Algorithms", "programming", 3, 3),
        Course("CS201", "Databases", "data", 2, 3),
        Course("CS202", "Advanced SQL", "data", 3, 3),
        Course("CS203", "Data Warehousing", "data", 3, 3),
        Course("CS204", "Data Mining", "data", 3, 3),
        Course("CS205", "Machine Learning", "ai", 3, 3),
        Course("CS206", "Deep Learning", "ai", 4, 3),
        Course("CS207", "Natural Language Processing", "ai", 4, 3),
        Course("CS208", "Computer Vision", "ai", 4, 3),
        Course("CS301", "Cloud Fundamentals", "cloud", 2, 3),
        Course("CS302", "Cloud Engineering", "cloud", 3, 3),
        Course("CS303", "DevOps Practices", "cloud", 3, 3),
        Course("CS304", "Distributed Systems", "cloud", 4, 3),
        Course("CS305", "Cybersecurity Basics", "security", 2, 3),
        Course("CS306", "Network Security", "security", 3, 3),
        Course("CS307", "Ethical Hacking", "security", 4, 3),
        Course("CS401", "Business Analytics", "analytics", 2, 3),
        Course("CS402", "Time Series Analytics", "analytics", 3, 3),
        Course("CS403", "Recommender Systems", "ai", 4, 3),
        Course("CS404", "Information Retrieval", "ai", 4, 3),
        Course("CS405", "Big Data Processing", "data", 4, 3),
        Course("CS406", "Software Engineering", "programming", 2, 3),
        Course("CS407", "MLOps", "ai", 4, 3),
    ]

    return pd.DataFrame([c.__dict__ for c in courses])


def build_students(n: int = 140) -> pd.DataFrame:
    majors = ["Computer Science", "Data Science", "Information Systems", "Engineering", "Business Analytics"]
    interests = ["programming", "data", "ai", "cloud", "security", "analytics"]

    student_ids = np.arange(20001, 20001 + n)
    gpa = np.clip(rng.normal(2.9, 0.45, n), 1.8, 4.0)
    attendance = np.clip(rng.normal(84, 9, n), 55, 100)
    learning_hours = np.clip(rng.normal(11, 4, n), 2, 28)

    primary_interest = rng.choice(interests, size=n)
    secondary_interest = [rng.choice([x for x in interests if x != pi]) for pi in primary_interest]

    return pd.DataFrame(
        {
            "student_id": student_ids,
            "major": rng.choice(majors, size=n),
            "gpa": np.round(gpa, 2),
            "attendance_rate": np.round(attendance, 1),
            "study_hours_week": np.round(learning_hours, 1),
            "primary_interest": primary_interest,
            "secondary_interest": secondary_interest,
        }
    )


def build_enrollments(students: pd.DataFrame, courses: pd.DataFrame) -> pd.DataFrame:
    rows = []
    terms = ["2024-Fall", "2025-Spring", "2025-Fall", "2026-Spring"]

    domain_to_courses = {
        d: courses.loc[courses["domain"] == d, "code"].tolist() for d in courses["domain"].unique()
    }

    for _, student in students.iterrows():
        sid = int(student["student_id"])
        pri = student["primary_interest"]
        sec = student["secondary_interest"]

        base_courses = ["CS101", "CS201", "CS406"]
        chosen = set(base_courses)

        pri_choices = rng.choice(domain_to_courses[pri], size=min(4, len(domain_to_courses[pri])), replace=False)
        sec_choices = rng.choice(domain_to_courses[sec], size=min(3, len(domain_to_courses[sec])), replace=False)
        chosen.update(pri_choices.tolist())
        chosen.update(sec_choices.tolist())

        extra_pool = [c for c in courses["code"].tolist() if c not in chosen]
        extra_count = int(rng.integers(1, 4))
        chosen.update(rng.choice(extra_pool, size=extra_count, replace=False).tolist())

        chosen = list(chosen)
        rng.shuffle(chosen)

        for i, c in enumerate(chosen):
            term = terms[min(i // 3, len(terms) - 1)]
            domain = courses.loc[courses["code"] == c, "domain"].iloc[0]

            interest_bonus = 7 if domain == pri else 4 if domain == sec else 0
            gpa_bonus = float(student["gpa"] - 2.0) * 8
            attendance_bonus = float(student["attendance_rate"] - 70) * 0.15

            grade = np.clip(rng.normal(70, 12) + interest_bonus + gpa_bonus + attendance_bonus, 50, 99)
            completed = 1 if grade >= 60 else 0

            rows.append(
                {
                    "student_id": sid,
                    "course_code": c,
                    "term": term,
                    "grade": round(float(grade), 1),
                    "completed": completed,
                }
            )

    enrollments = pd.DataFrame(rows).sort_values(["student_id", "term", "course_code"]).reset_index(drop=True)
    return enrollments


def main() -> None:
    courses = build_course_catalog()
    students = build_students()
    enrollments = build_enrollments(students, courses)

    courses.to_csv(DATA_DIR / "courses.csv", index=False)
    students.to_csv(DATA_DIR / "students.csv", index=False)
    enrollments.to_csv(DATA_DIR / "enrollments.csv", index=False)

    print("Saved course, student, and enrollment datasets to data/")
    print(f"Students: {len(students)}")
    print(f"Courses: {len(courses)}")
    print(f"Enrollment rows: {len(enrollments)}")


if __name__ == "__main__":
    main()
