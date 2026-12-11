
import streamlit as st
import pandas as pd
from auth import register_user, login_user
from database import initialize_database, save_analysis, get_analysis_history
initialize_database()
from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from recommender import generate_career_report
from job_data import jobs
from analytics import (
    create_skill_chart,
    create_match_chart,
    create_skill_gap_chart
)

from report_generator import generate_csv_report

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CareerAI",
    page_icon="🚀",
    layout="wide"
)


# -------- AUTHENTICATION --------

if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:

    st.title("CareerAI Account")

    login_tab, register_tab = st.tabs(
        ["Login", "Register"]
    )

    with login_tab:

        email = st.text_input("Email", key="login_email")
        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login"):

            user = login_user(email, password)

            if user:
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Invalid email or password.")

    with register_tab:

        name = st.text_input("Full Name", key="register_name")
        new_email = st.text_input("Email", key="register_email")
        new_password = st.text_input(
            "Password",
            type="password",
            key="register_password"
        )

        if st.button("Create Account"):

            success, message = register_user(
                name,
                new_email,
                new_password
            )

            if success:
                st.success(message + " Please login.")
            else:
                st.error(message)

    st.stop()


# -------- LOGGED-IN USER --------

st.sidebar.success(
    f"Welcome, {st.session_state.user['name']}!"
)

if st.sidebar.button("Logout"):
    st.session_state.user = None
    st.session_state.resume_text = ""
    st.session_state.report = []
    st.rerun()


# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    padding-top: 2rem;
}
h1 {
    color: #2563eb;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.title("🚀 CareerAI")
st.subheader("AI-Powered Career & Internship Recommendation System")

st.write(
    "Discover internships that match your skills, "
    "analyze your skill gaps and build your career roadmap."
)

st.divider()


# ---------------- SIDEBAR ----------------

st.sidebar.title("CareerAI Menu")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Resume Analysis",
        "Internship Recommendations",
        "Skill Gap Analysis",
        "Learning Roadmap"
    ]
)


# ---------------- SESSION STATE ----------------

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "report" not in st.session_state:
    st.session_state.report = []

if "career_goal" not in st.session_state:
    st.session_state.career_goal = "AI and Machine Learning Intern"


# ---------------- DASHBOARD ----------------
st.divider()
st.header("📊 Career Analytics")

skills = extract_skills(st.session_state.resume_text)

if skills:
    skill_chart = create_skill_chart(skills)

    if skill_chart:
        st.plotly_chart(
            skill_chart,
            use_container_width=True
        )

if st.session_state.report:

    match_chart = create_match_chart(
        st.session_state.report
    )

    st.plotly_chart(
        match_chart,
        use_container_width=True
    )
if page == "Dashboard":

    st.header("Welcome to CareerAI")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Available Internships", len(jobs))

    with col2:
        st.metric(
            "Detected Skills",
            len(extract_skills(st.session_state.resume_text))
        )

    with col3:
        st.metric(
            "Recommendations",
            len(st.session_state.report)
        )

    st.info(
        "Upload your resume and enter your career goal "
        "to discover suitable internship opportunities."
    )

    st.markdown("### How CareerAI Works")

    st.write("1. Upload your PDF resume.")
    st.write("2. Enter your career goal.")
    st.write("3. Analyze your skills.")
    st.write("4. Discover matching internships.")
    st.write("5. Follow your personalized learning roadmap.")


# ---------------- RESUME ANALYSIS ----------------

elif page == "Resume Analysis":

    st.header("📄 Resume Analysis")

    uploaded_file = st.file_uploader(
        "Upload your PDF resume",
        type=["pdf"]
    )

    if uploaded_file:

        if st.button("Analyze Resume"):

            try:
                import tempfile
                from pathlib import Path

                with tempfile.NamedTemporaryFile(
                    suffix=".pdf",
                    delete=False
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                try:
                    resume_text = extract_resume_text(temp_path)
                finally:
                    Path(temp_path).unlink(missing_ok=True)

                if not resume_text.strip():
                    st.error(
                        "No selectable text found. "
                        "This PDF may need OCR."
                    )
                else:
                    st.session_state.resume_text = resume_text

                    st.success("Resume analyzed successfully!")

                    detected = extract_skills(resume_text)

                    st.subheader("Detected Skills")

                    st.write(", ".join(detected) if detected else "No known skills detected.")

                    with st.expander("View extracted resume text"):
                        st.text(resume_text)

            except Exception as error:
                st.error(f"Resume analysis failed: {error}")


# ---------------- INTERNSHIP RECOMMENDATIONS ----------------

elif page == "Internship Recommendations":

    st.header("💼 Internship Recommendations")

    career_goal = st.text_input(
        "Enter your career goal",
        value=st.session_state.career_goal
    )

    if st.button("Find Matching Internships"):

        if not st.session_state.resume_text.strip():
            st.warning("Please analyze your resume first.")

        elif not career_goal.strip():
            st.warning("Please enter your career goal.")

        else:

            with st.spinner("Analyzing your profile..."):

                st.session_state.career_goal = career_goal

                st.session_state.report = generate_career_report(
                    st.session_state.resume_text,
                    jobs,
                    career_goal
                )

            st.success("Recommendations generated!")
            

    for item in st.session_state.report:

        job = item["job"]

        with st.container(border=True):

            st.subheader(job["title"])

            st.write("Company:", job["company"])

            st.metric(
                "Recommendation Score",
                f'{job["score"]}%'
            )

            st.progress(
                min(1.0, max(0.0, job["score"] / 100))
            )

            st.write(
                "Matched Skills:",
                ", ".join(job["matched_skills"]) or "None"
            )

            st.write(
                "Missing Skills:",
                ", ".join(job["missing_skills"]) or "None"
            )
            
    # Download CareerAI Report

    if st.session_state.report:

        csv_data = generate_csv_report(
            st.session_state.report
        )

        st.download_button(
            label="📥 Download Career Report",
            data=csv_data,
            file_name="careerai_report.csv",
            mime="text/csv"
        )



# ---------------- SKILL GAP ANALYSIS ----------------

elif page == "Skill Gap Analysis":

    st.header("📊 Skill Gap Analysis")

    if not st.session_state.report:
        st.info("Generate internship recommendations first.")

    else:

        selected_job = st.selectbox(
            "Select an internship",
            range(len(st.session_state.report)),
            format_func=lambda i: st.session_state.report[i]["job"]["title"]
        )
        
        

        item = st.session_state.report[selected_job]

        gap = item["skill_gap"]
        gap_chart = create_skill_gap_chart(gap)

        st.plotly_chart(
        gap_chart,
        use_container_width=True)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Skill Coverage",
                f'{gap["coverage"]}%'
            )

            st.write("### Matched Skills")

            for skill in gap["matched_skills"]:
                st.write("✅", skill)

        with col2:
            st.write("### Missing Skills")

            for skill in gap["missing_skills"]:
                st.write("📌", skill)


# ---------------- LEARNING ROADMAP ----------------

elif page == "Learning Roadmap":

    st.header("🎯 Personalized Learning Roadmap")

    if not st.session_state.report:
        st.info("Generate internship recommendations first.")

    else:

        selected_job = st.selectbox(
            "Choose an internship",
            range(len(st.session_state.report)),
            format_func=lambda i: st.session_state.report[i]["job"]["title"]
        )

        roadmap = st.session_state.report[selected_job]["roadmap"]

        if not roadmap:
            st.success(
                "You have all the skills listed for this internship!"
            )

        for index, item in enumerate(roadmap, start=1):

            with st.container(border=True):

                st.subheader(
                    f'{index}. {item["skill"].title()}'
                )

                st.write(item["learning_topic"])

st.divider()

st.caption(
    "CareerAI | AI-powered career guidance "
    "| Demo recommendations, not hiring guarantees"
)
history = get_analysis_history(
    st.session_state.user["id"]
)

st.subheader("Your Previous Career Analyses")

if history:
    history_df = pd.DataFrame(
        history,
        columns=["Career Goal", "Detected Skills", "Date"]
    )

    st.dataframe(history_df, use_container_width=True)
else:
    st.info("No previous analyses yet.")

save_analysis(
    st.session_state.user["id"],
    career_goal,
    extract_skills(st.session_state.resume_text)
)