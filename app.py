import streamlit as st
import pandas as pd

from resume_parser import extract_text_from_pdf

from skill_extractor import extract_skills

from information_extractor import (
    extract_name,
    extract_email,
    extract_phone,
    extract_education,
    extract_experience
)

from semantic_matcher import (
    calculate_semantic_similarity
)

from scoring import (
    calculate_skill_score,
    calculate_experience_score,
    calculate_education_score,
    calculate_final_score
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="🤖",
    layout="wide"
)


# ==================================================
# TITLE
# ==================================================

st.title(
    "🤖 AI Resume Screening & Smart Ranking System"
)

st.write(
    "An AI-powered system for screening, comparing "
    "and ranking candidates using semantic NLP."
)

st.divider()


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.header(
        "⚙️ Scoring System"
    )

    st.write(
        """
        Final Score:

        🎯 Skills — 40%

        🧠 Semantic Similarity — 25%

        💼 Experience — 20%

        🎓 Education — 15%
        """
    )

    st.divider()

    st.info(
        "Educational AI/ML project"
    )


# ==================================================
# JOB INFORMATION
# ==================================================

st.header(
    "💼 Job Information"
)


job_title = st.text_input(
    "Job Title",
    placeholder="Python Developer"
)


job_description = st.text_area(
    "Job Description",
    height=220,
    placeholder="""
We are looking for a Python Developer with experience
in Python, Machine Learning, SQL, Pandas and
Scikit-learn.

The candidate should have experience developing
machine learning applications.
"""
)


# ==================================================
# JOB REQUIREMENTS
# ==================================================

st.subheader(
    "📋 Job Requirements"
)


col1, col2 = st.columns(2)


with col1:

    required_skills_text = st.text_input(
        "Required Skills",
        placeholder=(
            "Python, SQL, Machine Learning, "
            "Pandas, Scikit-learn"
        )
    )


with col2:

    minimum_experience = st.number_input(
        "Minimum Experience (Years)",
        min_value=0.0,
        max_value=50.0,
        value=1.0,
        step=0.5
    )


required_education = st.selectbox(
    "Required Education",
    [
        "Any",
        "B.Tech",
        "B.E",
        "M.Tech",
        "M.E",
        "MCA",
        "BCA",
        "MBA",
        "B.Sc",
        "M.Sc",
        "B.Com"
    ]
)


# ==================================================
# RESUME UPLOAD
# ==================================================

st.header(
    "📎 Upload Candidate Resumes"
)


uploaded_resumes = st.file_uploader(
    "Upload multiple PDF resumes",
    type=["pdf"],
    accept_multiple_files=True
)


# ==================================================
# ANALYZE BUTTON
# ==================================================

if st.button(
    "🚀 Analyze Candidates",
    type="primary"
):

    # ------------------------------------------------
    # VALIDATION
    # ------------------------------------------------

    if not job_title.strip():

        st.error(
            "Please enter the job title."
        )

        st.stop()


    if not job_description.strip():

        st.error(
            "Please enter the job description."
        )

        st.stop()


    if not required_skills_text.strip():

        st.error(
            "Please enter the required skills."
        )

        st.stop()


    if not uploaded_resumes:

        st.error(
            "Please upload at least one resume."
        )

        st.stop()


    # ------------------------------------------------
    # REQUIRED SKILLS
    # ------------------------------------------------

    required_skills = set(
        extract_skills(
            required_skills_text
        )
    )


    # ------------------------------------------------
    # EDUCATION
    # ------------------------------------------------

    if required_education == "Any":

        education_requirements = []

    else:

        education_requirements = [
            required_education
        ]


    # ------------------------------------------------
    # RESULTS
    # ------------------------------------------------

    results = []


    progress = st.progress(0)


    total = len(
        uploaded_resumes
    )


    # =================================================
    # PROCESS RESUMES
    # =================================================

    for index, uploaded_resume in enumerate(
        uploaded_resumes
    ):

        # ---------------------------------------------
        # Extract resume text
        # ---------------------------------------------

        resume_text = extract_text_from_pdf(
            uploaded_resume
        )


        if not resume_text.strip():

            continue


        # ---------------------------------------------
        # Candidate information
        # ---------------------------------------------

        name = extract_name(
            resume_text
        )

        email = extract_email(
            resume_text
        )

        phone = extract_phone(
            resume_text
        )

        education = extract_education(
            resume_text
        )

        experience = extract_experience(
            resume_text
        )


        # ---------------------------------------------
        # Skills
        # ---------------------------------------------

        resume_skills = set(
            extract_skills(
                resume_text
            )
        )


        # ---------------------------------------------
        # Matched skills
        # ---------------------------------------------

        matched_skills = sorted(
            resume_skills.intersection(
                required_skills
            )
        )


        # ---------------------------------------------
        # Missing skills
        # ---------------------------------------------

        missing_skills = sorted(
            required_skills -
            resume_skills
        )


        # =============================================
        # SKILL SCORE
        # =============================================

        skill_score = calculate_skill_score(
            resume_skills,
            required_skills
        )


        # =============================================
        # SEMANTIC SCORE
        # =============================================

        semantic_score = calculate_semantic_similarity(
            resume_text,
            job_description
        )


        # =============================================
        # EXPERIENCE SCORE
        # =============================================

        experience_score = calculate_experience_score(
            experience,
            minimum_experience
        )


        # =============================================
        # EDUCATION SCORE
        # =============================================

        education_score = calculate_education_score(
            resume_text,
            education_requirements
        )


        # =============================================
        # FINAL SCORE
        # =============================================

        final_score = calculate_final_score(
            skill_score,
            semantic_score,
            experience_score,
            education_score
        )


        # =============================================
        # RECOMMENDATION
        # =============================================

        if final_score >= 80:

            recommendation = "Strong Match"

        elif final_score >= 60:

            recommendation = "Good Match"

        elif final_score >= 40:

            recommendation = "Moderate Match"

        else:

            recommendation = "Low Match"


        # =============================================
        # STORE RESULTS
        # =============================================

        results.append({

            "Name": name,

            "Email": email,

            "Phone": phone,

            "Education": ", ".join(
                education
            ) if education else "Not found",

            "Experience": experience,

            "Skill Score": skill_score,

            "Semantic Score": semantic_score,

            "Experience Score": experience_score,

            "Education Score": education_score,

            "Final Score": final_score,

            "Matched Skills": ", ".join(
                matched_skills
            ),

            "Missing Skills": ", ".join(
                missing_skills
            ),

            "Recommendation": recommendation,

            "Resume Text": resume_text
        })


        progress.progress(
            (index + 1) / total
        )


    # =================================================
    # VALIDATE RESULTS
    # =================================================

    if not results:

        st.error(
            "No readable resumes found."
        )

        st.stop()


    # =================================================
    # DATAFRAME
    # =================================================

    results_df = pd.DataFrame(
        results
    )


    # =================================================
    # SORT
    # =================================================

    results_df = results_df.sort_values(
        by="Final Score",
        ascending=False
    ).reset_index(
        drop=True
    )


    # =================================================
    # RANK
    # =================================================

    results_df.insert(
        0,
        "Rank",
        range(
            1,
            len(results_df) + 1
        )
    )


    # =================================================
    # SUCCESS
    # =================================================

    st.success(
        f"Analyzed {len(results_df)} candidates "
        f"for {job_title}."
    )


    st.divider()


    # =================================================
    # TOP CANDIDATE
    # =================================================

    st.header(
        "🏆 Best Candidate"
    )


    top = results_df.iloc[0]


    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            "Candidate",
            top["Name"]
        )


    with col2:

        st.metric(
            "Final Score",
            f'{top["Final Score"]}%'
        )


    with col3:

        st.metric(
            "Semantic Score",
            f'{top["Semantic Score"]}%'
        )


    with col4:

        st.metric(
            "Recommendation",
            top["Recommendation"]
        )


    st.divider()


    # =================================================
    # RANKING
    # =================================================

    st.header(
        "🏆 Candidate Ranking"
    )


    ranking_df = results_df[
        [
            "Rank",
            "Name",
            "Final Score",
            "Skill Score",
            "Semantic Score",
            "Experience Score",
            "Education Score",
            "Recommendation"
        ]
    ]


    st.dataframe(
        ranking_df,
        use_container_width=True,
        hide_index=True
    )


    # =================================================
    # FILTER
    # =================================================

    st.subheader(
        "🔎 Filter Candidates"
    )


    minimum_score_filter = st.slider(
        "Minimum Final Score",
        min_value=0,
        max_value=100,
        value=0
    )


    filtered_df = results_df[
        results_df["Final Score"]
        >= minimum_score_filter
    ]


    st.write(
        f"{len(filtered_df)} candidate(s) "
        f"match the selected score."
    )


    st.dataframe(
        filtered_df[
            [
                "Rank",
                "Name",
                "Final Score",
                "Recommendation"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )


    # =================================================
    # CHART
    # =================================================

    st.header(
        "📊 Candidate Comparison"
    )


    chart_data = results_df[
        [
            "Name",
            "Final Score"
        ]
    ].set_index(
        "Name"
    )


    st.bar_chart(
        chart_data
    )


    # =================================================
    # DETAILED ANALYSIS
    # =================================================

    st.header(
        "🔎 Detailed Candidate Analysis"
    )


    for _, candidate in results_df.iterrows():

        with st.expander(
            f'#{candidate["Rank"]} '
            f'{candidate["Name"]} — '
            f'{candidate["Final Score"]}%'
        ):

            # -----------------------------------------
            # INFORMATION
            # -----------------------------------------

            st.subheader(
                "👤 Candidate Information"
            )


            col1, col2 = st.columns(2)


            with col1:

                st.write(
                    f'**Name:** {candidate["Name"]}'
                )

                st.write(
                    f'**Email:** {candidate["Email"]}'
                )

                st.write(
                    f'**Phone:** {candidate["Phone"]}'
                )


            with col2:

                st.write(
                    f'**Education:** '
                    f'{candidate["Education"]}'
                )

                st.write(
                    f'**Experience:** '
                    f'{candidate["Experience"]} years'
                )

                st.write(
                    f'**Recommendation:** '
                    f'{candidate["Recommendation"]}'
                )


            # -----------------------------------------
            # SCORE BREAKDOWN
            # -----------------------------------------

            st.subheader(
                "📊 AI Score Breakdown"
            )


            col1, col2 = st.columns(2)


            with col1:

                st.write(
                    f'🎯 Skill Score: '
                    f'{candidate["Skill Score"]}%'
                )

                st.progress(
                    candidate["Skill Score"] / 100
                )


                st.write(
                    f'🧠 Semantic Score: '
                    f'{candidate["Semantic Score"]}%'
                )

                st.progress(
                    candidate["Semantic Score"] / 100
                )


            with col2:

                st.write(
                    f'💼 Experience Score: '
                    f'{candidate["Experience Score"]}%'
                )

                st.progress(
                    candidate["Experience Score"] / 100
                )


                st.write(
                    f'🎓 Education Score: '
                    f'{candidate["Education Score"]}%'
                )

                st.progress(
                    candidate["Education Score"] / 100
                )


            st.success(
                f'🤖 Final AI Score: '
                f'{candidate["Final Score"]}%'
            )


            # -----------------------------------------
            # SKILLS
            # -----------------------------------------

            col1, col2 = st.columns(2)


            with col1:

                st.subheader(
                    "✅ Matched Skills"
                )


                if candidate[
                    "Matched Skills"
                ]:

                    for skill in candidate[
                        "Matched Skills"
                    ].split(", "):

                        st.write(
                            f"✓ {skill.title()}"
                        )

                else:

                    st.write(
                        "No matched skills."
                    )


            with col2:

                st.subheader(
                    "❌ Missing Skills"
                )


                if candidate[
                    "Missing Skills"
                ]:

                    for skill in candidate[
                        "Missing Skills"
                    ].split(", "):

                        st.write(
                            f"• {skill.title()}"
                        )

                else:

                    st.write(
                        "No major missing skills."
                    )


            # -----------------------------------------
            # RESUME
            # -----------------------------------------

            with st.expander(
                "📄 View Resume Text"
            ):

                st.text(
                    candidate["Resume Text"]
                )


    # =================================================
    # EXPORT
    # =================================================

    st.divider()


    st.header(
        "⬇️ Download Report"
    )


    export_df = results_df[
        [
            "Rank",
            "Name",
            "Email",
            "Phone",
            "Education",
            "Experience",
            "Skill Score",
            "Semantic Score",
            "Experience Score",
            "Education Score",
            "Final Score",
            "Matched Skills",
            "Missing Skills",
            "Recommendation"
        ]
    ]


    csv_data = export_df.to_csv(
        index=False
    )


    st.download_button(
        label="📥 Download AI Screening Report",
        data=csv_data,
        file_name="AI_resume_screening_report.csv",
        mime="text/csv"
    )