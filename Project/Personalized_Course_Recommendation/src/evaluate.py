from __future__ import annotations

from pathlib import Path
import pandas as pd

from recommender import PersonalizedCourseRecommender


def evaluate_hit_rate_at_k(project_dir: Path, k: int = 5) -> dict:
    data_dir = project_dir / "data"
    enrollments = pd.read_csv(data_dir / "enrollments.csv")

    completed = enrollments[enrollments["completed"] == 1].copy()
    completed = completed.sort_values(["student_id", "term", "course_code"]).reset_index(drop=True)

    holdout = completed.groupby("student_id").tail(1)
    train = completed.drop(index=holdout.index)

    tmp_dir = project_dir / "data" / "_eval"
    tmp_dir.mkdir(parents=True, exist_ok=True)

    students = pd.read_csv(data_dir / "students.csv")
    courses = pd.read_csv(data_dir / "courses.csv")

    students.to_csv(tmp_dir / "students.csv", index=False)
    courses.to_csv(tmp_dir / "courses.csv", index=False)
    train.to_csv(tmp_dir / "enrollments.csv", index=False)

    engine = PersonalizedCourseRecommender(tmp_dir)

    hits = 0
    total = 0

    for _, row in holdout.iterrows():
        sid = int(row["student_id"])
        true_course = row["course_code"]
        recs = engine.recommend(sid, top_k=k)
        pred_courses = {r.course_code for r in recs}
        hits += int(true_course in pred_courses)
        total += 1

    hit_rate = hits / total if total else 0.0

    # Cleanup temporary evaluation files.
    for p in tmp_dir.glob("*.csv"):
        p.unlink(missing_ok=True)
    tmp_dir.rmdir()

    return {"hit_rate_at_k": hit_rate, "k": k, "evaluated_students": total}


if __name__ == "__main__":
    project_dir = Path(__file__).resolve().parents[1]
    metrics = evaluate_hit_rate_at_k(project_dir, k=5)
    print("Evaluation Results")
    print(f"Hit Rate@{metrics['k']}: {metrics['hit_rate_at_k']:.3f}")
    print(f"Evaluated students: {metrics['evaluated_students']}")
