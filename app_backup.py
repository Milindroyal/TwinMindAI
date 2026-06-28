import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import sqlite3

model = joblib.load("career_model.pkl")
le = joblib.load("label_encoder.pkl")

st.set_page_config(
    page_title="TwinMind AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 TwinMind AI")
st.subheader("Intelligent Career Prediction and Placement Readiness System")

st.sidebar.title("TwinMind AI")
page = st.sidebar.radio(
    "Menu",
    ["Career Prediction", "History", "About"]
)

conn = sqlite3.connect("students.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS history(
    name TEXT,
    email TEXT,
    career TEXT,
    score INTEGER
)
""")
conn.commit()

if page == "Career Prediction":

    st.header("Student Details")

    name = st.text_input("Student Name")
    email = st.text_input("Email")
    college = st.text_input("College")

    resume = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx"]
    )

    if resume:
        st.success("Resume Uploaded Successfully!")

    st.header("Academic Details")

    cgpa = st.slider("CGPA", 5.0, 10.0, 7.5)

    python_skill = st.selectbox("Python", [0, 1])
    sql_skill = st.selectbox("SQL", [0, 1])
    ml_skill = st.selectbox("Machine Learning", [0, 1])
    dl_skill = st.selectbox("Deep Learning", [0, 1])

    communication = st.slider(
        "Communication Skills",
        1,
        10,
        7
    )

    if st.button("Predict Career"):

        data = pd.DataFrame(
            [[
                cgpa,
                python_skill,
                sql_skill,
                ml_skill,
                dl_skill,
                communication
            ]],
            columns=[
                "CGPA",
                "Python",
                "SQL",
                "ML",
                "DL",
                "Communication"
            ]
        )

        prediction = model.predict(data)
        career = le.inverse_transform(prediction)

        st.success(
            f"🎯 Predicted Career: {career[0]}"
        )

        score = int(
            (cgpa / 10) * 40
            + communication * 4
            + (
                python_skill
                + sql_skill
                + ml_skill
                + dl_skill
            ) * 5
        )

        st.metric(
            "📊 Placement Readiness Score",
            f"{score}%"
        )

        missing = []

        if ml_skill == 0:
            missing.append("Machine Learning")

        if dl_skill == 0:
            missing.append("Deep Learning")

        if sql_skill == 0:
            missing.append("SQL")

        if python_skill == 0:
            missing.append("Python")

        if missing:
            st.warning("⚠️ Skills to Improve")
            for skill in missing:
                st.write("•", skill)
        else:
            st.success("✅ Excellent Skill Set!")

        st.subheader("📈 Placement Progress")
        st.progress(score / 100)

        if score >= 80:
            st.success("🎉 You are placement ready!")
        elif score >= 60:
            st.warning("🙂 You need some improvement.")
        else:
            st.error("📚 Focus on skill development.")

        st.subheader(
            "🗺️ Personalized Learning Roadmap"
        )

        if career[0] == "ML Engineer":
            st.write("""
Week 1 - Python Advanced

Week 2 - Machine Learning

Week 3 - Deep Learning

Week 4 - Build Projects and Deployment
""")

        elif career[0] == "Data Scientist":
            st.write("""
Week 1 - Statistics

Week 2 - Python Libraries

Week 3 - Machine Learning

Week 4 - Data Science Projects
""")

        else:
            st.write("""
Week 1 - Python Basics

Week 2 - SQL

Week 3 - Projects

Week 4 - Interview Preparation
""")

        st.subheader("📊 Score Visualization")

        chart = px.bar(
            x=["Placement Score"],
            y=[score],
            labels={
                "x": "",
                "y": "Score"
            },
            title="Placement Readiness Score"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

        report = f"""
TwinMind AI Report

Student Name: {name}
Email: {email}
College: {college}

Predicted Career:
{career[0]}

Placement Score:
{score}%

Missing Skills:
{', '.join(missing) if missing else 'None'}
"""


    prediction = model.predict(data)
    career = le.inverse_transform(prediction)

    st.success(f"🎯 Predicted Career: {career[0]}")

    score = ...

    st.metric(
        "📊 Placement Readiness Score",
        f"{score}%"
    )

    missing = []

    if ml_skill == 0:
        missing.append("Machine Learning")
        conn.commit()

elif page == "History":

    st.header("Prediction History")

    df = pd.read_sql_query(
        "SELECT * FROM history",
        conn
    )

    st.dataframe(df)

    if len(df) > 0:

        st.subheader("Career Distribution")

        fig = px.pie(
            df,
            names="career"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        avg = int(df["score"].mean())

        st.metric(
            "📈 Average Score",
            f"{avg}%"
        )

        top = (
            df["career"]
            .value_counts()
            .reset_index()
        )

        top.columns = [
            "career",
            "count"
        ]

        st.metric(
            "🏆 Most Predicted Career",
            top["career"][0]
        )

elif page == "About":

    st.header("About TwinMind AI")

    st.write("""
TwinMind AI is an AI-powered system that predicts suitable careers,
calculates placement readiness score,
identifies missing skills,
and provides personalized learning roadmaps.

Technologies Used:
• Python
• Streamlit
• Machine Learning
• SQLite Database
• Plotly
""")

st.markdown("---")
st.caption(
    "Developed by Milind | TwinMind AI | Final Year Project"
)

conn.close()