from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class Recommendation:
    course_code: str
    title: str
    domain: str
    final_score: float
    content_score: float
    collaborative_score: float
    association_score: float


class PersonalizedCourseRecommender:
    def __init__(self, data_dir: str | Path):
        self.data_dir = Path(data_dir)
        self.students = pd.read_csv(self.data_dir / "students.csv")
        self.courses = pd.read_csv(self.data_dir / "courses.csv")
        self.enrollments = pd.read_csv(self.data_dir / "enrollments.csv")

        self._prepare_artifacts()

    def _prepare_artifacts(self) -> None:
        completed = self.enrollments[self.enrollments["completed"] == 1].copy()

        # Binary student-course matrix for collaborative filtering.
        self.student_course_matrix = (
            completed.assign(value=1)
            .pivot_table(index="student_id", columns="course_code", values="value", fill_value=0)
            .sort_index()
        )

        self.similarity_matrix = pd.DataFrame(
            cosine_similarity(self.student_course_matrix),
            index=self.student_course_matrix.index,
            columns=self.student_course_matrix.index,
        )

        # Average grades per student and domain support content-based scoring.
        merged = completed.merge(self.courses[["code", "domain"]], left_on="course_code", right_on="code", how="left")
        self.domain_grade = (
            merged.groupby(["student_id", "domain"])["grade"].mean().unstack(fill_value=0)
        )

        self.course_popularity = completed["course_code"].value_counts(normalize=True).to_dict()

    def _content_scores(self, student_id: int, candidate_courses: List[str]) -> Dict[str, float]:
        student_row = self.students[self.students["student_id"] == student_id].iloc[0]
        pri = student_row["primary_interest"]
        sec = student_row["secondary_interest"]

        domain_perf = self.domain_grade.loc[student_id].to_dict() if student_id in self.domain_grade.index else {}
        max_perf = max(domain_perf.values()) if domain_perf else 1.0

        scores = {}
        for code in candidate_courses:
            course = self.courses[self.courses["code"] == code].iloc[0]
            domain = course["domain"]
            level = int(course["level"])

            interest_score = 1.0 if domain == pri else 0.75 if domain == sec else 0.4
            perf_score = (domain_perf.get(domain, 65.0) / max(max_perf, 65.0))
            level_adjust = 1.0 if level <= 3 else 0.9
            scores[code] = float(interest_score * 0.55 + perf_score * 0.35 + level_adjust * 0.10)

        return scores

    def _collaborative_scores(self, student_id: int, candidate_courses: List[str], neighbor_k: int = 12) -> Dict[str, float]:
        if student_id not in self.similarity_matrix.index:
            return {c: 0.0 for c in candidate_courses}

        sim_series = self.similarity_matrix.loc[student_id].drop(index=student_id).sort_values(ascending=False)
        neighbors = sim_series.head(neighbor_k)

        scores = {c: 0.0 for c in candidate_courses}
        denom = float(neighbors.sum()) if float(neighbors.sum()) > 1e-9 else 1.0

        for neigh_id, sim in neighbors.items():
            neigh_courses = self.student_course_matrix.loc[neigh_id]
            for code in candidate_courses:
                scores[code] += float(sim) * float(neigh_courses.get(code, 0.0))

        for code in scores:
            scores[code] = scores[code] / denom

        return scores

    def _association_scores(self, student_id: int, candidate_courses: List[str]) -> Dict[str, float]:
        completed = self.enrollments[(self.enrollments["student_id"] == student_id) & (self.enrollments["completed"] == 1)]
        completed_set = set(completed["course_code"].tolist())

        all_completed = self.enrollments[self.enrollments["completed"] == 1]
        student_baskets = all_completed.groupby("student_id")["course_code"].apply(set)

        # Confidence-like score: P(candidate | any completed course in basket)
        scores = {c: 0.0 for c in candidate_courses}

        if not completed_set:
            return scores

        for code in candidate_courses:
            numer = 0
            denom = 0
            for basket in student_baskets:
                if code in basket:
                    numer += len(completed_set.intersection(basket))
                denom += len(completed_set.intersection(basket))

            scores[code] = float(numer / denom) if denom > 0 else 0.0

        return scores

    def recommend(self, student_id: int, top_k: int = 5) -> List[Recommendation]:
        taken_courses = set(
            self.enrollments[(self.enrollments["student_id"] == student_id) & (self.enrollments["completed"] == 1)][
                "course_code"
            ].tolist()
        )

        all_courses = set(self.courses["code"].tolist())
        candidates = sorted(list(all_courses - taken_courses))

        content = self._content_scores(student_id, candidates)
        collab = self._collaborative_scores(student_id, candidates)
        assoc = self._association_scores(student_id, candidates)

        recommendations: List[Recommendation] = []
        for code in candidates:
            popularity = self.course_popularity.get(code, 0.01)
            final_score = 0.45 * content[code] + 0.35 * collab[code] + 0.15 * assoc[code] + 0.05 * popularity
            course_row = self.courses[self.courses["code"] == code].iloc[0]
            recommendations.append(
                Recommendation(
                    course_code=code,
                    title=str(course_row["title"]),
                    domain=str(course_row["domain"]),
                    final_score=float(final_score),
                    content_score=float(content[code]),
                    collaborative_score=float(collab[code]),
                    association_score=float(assoc[code]),
                )
            )

        recommendations.sort(key=lambda r: r.final_score, reverse=True)
        return recommendations[:top_k]


if __name__ == "__main__":
    project_dir = Path(__file__).resolve().parents[1]
    engine = PersonalizedCourseRecommender(project_dir / "data")

    sample_student = int(engine.students["student_id"].iloc[0])
    recs = engine.recommend(sample_student, top_k=5)
    print(f"Recommendations for student {sample_student}")
    for r in recs:
        print(f"- {r.course_code}: {r.title} | score={r.final_score:.3f}")
