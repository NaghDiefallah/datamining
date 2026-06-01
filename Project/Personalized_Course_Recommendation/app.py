from __future__ import annotations

from pathlib import Path
import streamlit as st
import pandas as pd

from src.recommender import PersonalizedCourseRecommender


st.set_page_config(page_title="Personalized Course Recommendation", layout="wide")

project_dir = Path(__file__).resolve().parent
engine = PersonalizedCourseRecommender(project_dir / "data")

students = engine.students.copy()

st.title("Personalized Course Recommendation")
st.caption("Hybrid recommendation using content-based signals, collaborative filtering, and association patterns.")

col1, col2 = st.columns([1, 2])

with col1:
    sid = st.selectbox("Select Student ID", options=students["student_id"].tolist(), index=0)
    top_k = st.slider("Number of recommendations", min_value=3, max_value=10, value=5)

    student_row = students[students["student_id"] == sid].iloc[0]
    st.subheader("Student Profile")
    st.write(
        {
            "Major": student_row["major"],
            "GPA": float(student_row["gpa"]),
            "Attendance Rate": float(student_row["attendance_rate"]),
            "Study Hours/Week": float(student_row["study_hours_week"]),
            "Primary Interest": student_row["primary_interest"],
            "Secondary Interest": student_row["secondary_interest"],
        }
    )

with col2:
    recs = engine.recommend(int(sid), top_k=int(top_k))
    rec_df = pd.DataFrame(
        [
            {
                "Course Code": r.course_code,
                "Course Title": r.title,
                "Domain": r.domain,
                "Final Score": round(r.final_score, 4),
                "Content": round(r.content_score, 4),
                "Collaborative": round(r.collaborative_score, 4),
                "Association": round(r.association_score, 4),
            }
            for r in recs
        ]
    )

    st.subheader("Recommended Courses")
    st.dataframe(rec_df, use_container_width=True)

    st.subheader("Score Decomposition")
    st.bar_chart(rec_df.set_index("Course Code")[["Content", "Collaborative", "Association"]])

st.divider()
st.markdown(
    """
    **Method Summary**

    - Content-based: aligns courses with student interests and domain performance.
    - Collaborative filtering: leverages behavior from similar students.
    - Association patterns: boosts courses frequently taken with already-completed courses.
    """
)
