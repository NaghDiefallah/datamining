from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt


def add_title_slide(prs: Presentation, title: str, subtitle: str) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle


def add_bullet_slide(prs: Presentation, title: str, bullets: list[str]) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    tf = slide.shapes.placeholders[1].text_frame
    tf.clear()

    for i, item in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.size = Pt(22)


def main() -> None:
    out_path = Path(__file__).resolve().parent / "Final_Project_Presentation.pptx"

    prs = Presentation()

    add_title_slide(
        prs,
        "Personalized Course Recommendation Application",
        "Nagh Hassan Ahmed | Software Engineering 4th level | 2025/2026",
    )

    add_bullet_slide(
        prs,
        "Problem and Objective",
        [
            "Students need data-driven support for effective course selection.",
            "The project recommends suitable courses using academic profile and learning behavior.",
            "The goal is to improve decision quality for students and advisors.",
        ],
    )

    add_bullet_slide(
        prs,
        "Dataset and Features",
        [
            "Students: 140, Courses: 25, Enrollment records: 1494.",
            "Key features: GPA, attendance, study hours, interests, completed courses, grades.",
            "Data prepared as structured CSV files for modeling and interface integration.",
        ],
    )

    add_bullet_slide(
        prs,
        "Hybrid Recommendation Method",
        [
            "Content-based scoring aligns courses with student interests and domain performance.",
            "Collaborative filtering uses cosine similarity among student course histories.",
            "Association-pattern scoring boosts courses that co-occur with completed courses.",
        ],
    )

    add_bullet_slide(
        prs,
        "System Architecture",
        [
            "Data generation: src/generate_data.py",
            "Recommendation engine: src/recommender.py",
            "Evaluation: src/evaluate.py (Hit Rate@K)",
            "Interactive web interface: app.py (Streamlit)",
        ],
    )

    add_bullet_slide(
        prs,
        "Results",
        [
            "Evaluation metric: Hit Rate@5",
            "Achieved performance: 0.807 on 140 evaluated students.",
            "Top-k recommendations are explainable with score decomposition.",
        ],
    )

    add_bullet_slide(
        prs,
        "Conclusion and Future Work",
        [
            "The project delivers a complete and practical recommendation pipeline.",
            "The hybrid model balances personalization, similarity, and behavioral patterns.",
            "Future work: real university data, prerequisite constraints, and semester planning.",
        ],
    )

    prs.save(out_path)
    print(f"Saved presentation: {out_path}")


if __name__ == "__main__":
    main()
