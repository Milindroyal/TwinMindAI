import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import sqlite3
from PyPDF2 import PdfReader
from docx import Document
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import smtplib
from email.message import EmailMessage


def create_pdf(name, email, college, career, score, ats_score):
    filename = "TwinMind_Report.pdf"

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("<b>TwinMind AI Report</b>", styles['Title']))
    elements.append(Spacer(1, 20))

    elements.append(Paragraph(f"Name: {name}", styles['Normal']))
    elements.append(Paragraph(f"Email: {email}", styles['Normal']))
    elements.append(Paragraph(f"College: {college}", styles['Normal']))
    elements.append(Paragraph(f"Predicted Career: {career}", styles['Normal']))
    elements.append(Paragraph(f"Placement Score: {score}%", styles['Normal']))
    elements.append(Paragraph(f"ATS Score: {ats_score}%", styles['Normal']))

    doc.build(elements)

    return filename
def send_email(receiver_email, pdf_file):
    sender_email = "simcitybuild06@gmail.com"
    sender_password = "ztkq kadh lyss qhrj"

    msg = EmailMessage()
    msg["Subject"] = "TwinMind AI Career Report"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content(
        "Hello,\n\nYour TwinMind AI Report is attached.\n\nThank you."
    )

    with open(pdf_file, "rb") as f:
        file_data = f.read()

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="pdf",
        filename="TwinMind_Report.pdf"
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as smtp:
        smtp.login(
            sender_email,
            sender_password
        )
        smtp.send_message(msg)

model = joblib.load("career_model.pkl")
le = joblib.load("label_encoder.pkl")

st.set_page_config(
    page_title="TwinMind AI",
    page_icon="",
    layout="wide"
)
st.markdown("""
<style>
.main {
    background-color:#0E1117;
}
.stApp {
    background: linear-gradient(135deg,#0F172A,#1E293B);
}

h1,h2,h3,h4{
    color:white;
}

[data-testid="stMetricValue"]{
    font-size:28px;
    color:#00E5FF;
}

div[data-testid="stMetric"]{
    background:#1F2937;
    padding:15px;
    border-radius:15px;
    border:1px solid #334155;
}

.stButton>button{
    width:100%;
    border-radius:12px;
    background:linear-gradient(90deg,#2563EB,#06B6D4);
    color:white;
    font-weight:bold;
    height:50px;
    border:none;
    transition:0.3s;
}

.stButton>button:hover{
    transform:scale(1.03);
    box-shadow:0 0 20px #38BDF8;
}

.stButton>button:hover{
    background:#1D4ED8;
}

section[data-testid="stSidebar"]{
    background:#111827;
}

div.stProgress>div>div{
    background:#22C55E;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<div style="
background:linear-gradient(90deg,#2563EB,#06B6D4);
padding:25px;
border-radius:15px;
color:white;
text-align:center;
margin-bottom:20px;
">

<h2> Welcome to TwinMind AI</h2>

<h4>AI Powered Career Prediction & Placement Readiness Platform</h4>

Predict • Analyze • Improve • Get Placed

</div>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style='text-align:center;
color:#38BDF8;
font-size:48px;'>
 TwinMind AI
</h1>
""",unsafe_allow_html=True)

st.markdown("""
<h4 style='text-align:center;color:#CBD5E1;'>
AI Powered Career Prediction • ATS Analysis • Placement Dashboard
</h4>
""",unsafe_allow_html=True)
st.sidebar.title("TwinMind AI")

page = st.sidebar.radio(
    "Menu",
    [
        "Career Prediction",
        "History",
        "About"
    ]
)
st.sidebar.subheader(" TwinMind AI Assistant")
question = st.sidebar.text_input("💬 Ask AI")

if question:
    q = question.lower()

    if "python" in q:
        st.sidebar.success("Learn Python, OOP, DSA and Projects.")

    elif "ml" in q:
        st.sidebar.success("Learn ML, Statistics, Pandas and Scikit-learn.")

    elif "data" in q:
        st.sidebar.success("Learn SQL, Power BI, Python and Machine Learning.")

    elif "ml engineer" in q:
        st.sidebar.success("ML Engineers build and deploy machine learning models.")

    elif "data scientist" in q:
        st.sidebar.success("Data Scientists analyze data and create predictive models.")

    elif "improve ats" in q:
        st.sidebar.success("Add projects, certifications and skills to improve ATS score.")

    else:
        st.sidebar.info("TwinMind AI will support more questions soon.")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title(" TwinMind AI Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    st.stop()

conn = sqlite3.connect("students.db")
c = conn.cursor()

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
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(" Accuracy", "96%")
    col2.metric(" Students", "500+")
    col3.metric(" Companies", "100+")
    col4.metric(" AI Models", "3")

    st.header("Student Details")

    name = st.text_input("Student Name")
    email = st.text_input("Email")
    college = st.text_input("College")

    resume = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx"]
    )

    resume_text = ""

    if resume:

        st.success(
            "Resume Uploaded Successfully!"
        )

        if resume.name.endswith(".pdf"):

            pdf = PdfReader(resume)

            for page_pdf in pdf.pages:
                text = page_pdf.extract_text()

                if text:
                    resume_text += text.lower()

        elif resume.name.endswith(".docx"):

            doc = Document(resume)

            for para in doc.paragraphs:
                resume_text += para.text.lower()

    st.header("Academic Details")

    cgpa = st.slider(
        "CGPA",
        5.0,
        10.0,
        7.5
    )

    python_skill = st.selectbox(
        "Python",
        [0, 1]
    )

    sql_skill = st.selectbox(
        "SQL",
        [0, 1]
    )

    ml_skill = st.selectbox(
        "Machine Learning",
        [0, 1]
    )

    dl_skill = st.selectbox(
        "Deep Learning",
        [0, 1]
    )

    communication = st.slider(
        "Communication Skills",
        1,
        10,
        7
    )

    if st.button("Predict Career"):
        if not name or not email or not college:
            st.error("Please fill Name, Email and College.")
            st.stop()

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

        with st.spinner(" TwinMind AI is analyzing your profile..."):
            prediction = model.predict(data)
        career = le.inverse_transform(prediction)

        st.success(
            f" Predicted Career: {career[0]}"
        )
        
        st.subheader(" Student Profile")

        st.info(f"""
             Name: {name}

             College: {college}

             Email: {email}

             Predicted Career: {career[0]}
            """)
        st.subheader(" AI Skill Recommendations")
        
        if career[0] == "ML Engineer":
            st.write(" Python Advanced")
            st.write(" Machine Learning")
            st.write(" Deep Learning")
            st.write(" TensorFlow")
            st.write(" MLOps")
            st.write(" Docker")
        elif career[0] == "Data Scientist":
            st.write(" Statistics")
            st.write(" Pandas")
            st.write(" NumPy")
            st.write(" Machine Learning")
            st.write(" Data Visualization")
            st.write(" SQL")
        elif career[0] == "Data Scientist":
            st.write(" Statistics")
            st.write(" Pandas")
            st.write(" NumPy")
            st.write(" Machine Learning")
            st.write(" Data Visualization")
            st.write(" SQL")
        else:
            st.write(" Python")
            st.write(" SQL")
            st.write(" DSA")
            st.write(" Projects")
            st.write(" Aptitude")
            st.write(" Communication Skills")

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
        st.subheader("🎯 Prediction Confidence")

        confidence = min(score,95)

        st.progress(confidence/100)

        st.metric("Confidence",f"{confidence}%")
        id="x0t6pw"
        ats_score = 0

        skills = [
            "python",
            "sql",
            "machine learning",
            "deep learning",
            "project",
            "internship",
            "certificate"
        ]

        for skill in skills:
            if skill in resume_text:
                ats_score += 10

        ats_score = min(ats_score, 100)

        st.metric(
            " ATS Resume Score",
            f"{ats_score}%"
        )
        st.subheader(" Resume Suggestions")
        if ats_score < 60:
            st.error(
                "Add more projects, certifications and technical skills."
            )
        elif ats_score < 80:
            st.warning(
                "Good resume. Add internships and achievements."
            )
        else:
            st.success(
                "Excellent ATS-friendly resume!"
            )

        if ats_score >= 80:
            st.success(
                " Excellent Resume!"
            )
        elif ats_score >= 60:
            st.warning(
                " Good Resume. Add more projects."
            )
        else:
            st.error(
                " Resume needs improvement."
            )

        st.metric(
            " Placement Readiness Score",
            f"{score}%"
        )
        col1, col2, col3 = st.columns(3)

        col1.metric("CGPA", cgpa)
        col2.metric("ATS", f"{ats_score}%")
        col3.metric("Placement", f"{score}%")
        st.subheader(" Dashboard Overview")

        dashboard = pd.DataFrame({
            "Category": ["ATS", "Placement", "Python", "SQL", "Communication"],
            "Score": [
                ats_score,
                score,
                python_skill * 10,
                sql_skill * 10,
                communication * 10
            ]
        })

        chart = px.bar(
            dashboard,
            x="Category",
            y="Score",
            color="Category",
            title="Overall Performance"
        )

        st.plotly_chart(chart, width="stretch")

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
            st.warning(" Skills to Improve")

            for item in missing:
                st.write("•", item)
        else:
            st.success(
                " Excellent Skill Set!"
            )

        st.subheader(
            " Placement Progress"
        )

        st.progress(score / 100)

        if score >= 80:
            st.balloons()
            st.success(
                "🎉 You are placement ready!"
            )
        elif score >= 60:
            st.warning(
                "🙂 You need some improvement."
            )
        else:
            st.error(
                " Focus on skill development."
            )

        st.subheader(
            " Recommended Companies"
        )
        st.subheader(" Expected Salary")

        if career[0] == "Software Engineer":
            salary = "₹4 LPA - ₹10 LPA"

        elif career[0] == "Data Scientist":
            salary = "₹6 LPA - ₹15 LPA"

        elif career[0] == "ML Engineer":
            salary = "₹8 LPA - ₹18 LPA"

        else:
            salary = "₹3 LPA - ₹8 LPA"

        st.success(f"Expected Salary Package: {salary}")
        st.subheader(" Salary Growth")

        salary_data = pd.DataFrame({
            "Experience": ["Fresher", "2 Years", "5 Years", "8 Years"],
            "Salary (LPA)": [6, 10, 18, 28]
        })

        salary_fig = px.line(
            salary_data,
            x="Experience",
            y="Salary (LPA)",
            markers=True,
            title="Career Salary Growth"
        )

        st.plotly_chart(salary_fig, width="stretch")
        st.subheader(" Skill Distribution")

        skill_fig = px.pie(
            values=[python_skill, sql_skill, ml_skill, dl_skill],
            names=["Python", "SQL", "ML", "DL"],
            title="Technical Skills"
        )

        st.plotly_chart(skill_fig, width="stretch")
        st.subheader(" Skills Radar Chart")

        radar = pd.DataFrame({
            "Skill": ["Python", "SQL", "ML", "DL", "Communication"],
            "Score": [
                python_skill * 10,
                sql_skill * 10,
                ml_skill * 10,
                dl_skill * 10,
                communication * 10
            ]
        })

        radar_fig = px.line_polar(
            radar,
            r="Score",
            theta="Skill",
            line_close=True,
            title="Overall Skill Analysis"
        )

        st.plotly_chart(radar_fig, width="stretch")
        st.subheader(" Resume Strength")

        resume_score = ats_score

        st.progress(resume_score / 100)

        if resume_score >= 80:
            st.success("Excellent Resume ⭐⭐⭐⭐⭐")
        elif resume_score >= 60:
            st.warning("Good Resume ⭐⭐⭐")
        else:
            st.error("Resume Needs Improvement ⭐")
            st.subheader(" Recommended Companies")
            companies = {
                "Google": "https://careers.google.com/",
                "Microsoft": "https://careers.microsoft.com/",
                "Amazon": "https://www.amazon.jobs/",
                "TCS": "https://www.tcs.com/careers",
                "Infosys": "https://career.infosys.com/",
                "Accenture": "https://www.accenture.com/in-en/careers",
                "Wipro": "https://careers.wipro.com/",
                "Cognizant": "https://careers.cognizant.com/"
            }

        if score >= 85:
            selected = ["Google", "Microsoft", "Amazon"]
        elif score >= 70:
            selected = ["TCS", "Infosys", "Accenture"]
        else:
            selected = ["Wipro", "Cognizant"]

        for company in selected:
            st.markdown(f"###  {company}")
            st.link_button(f"Apply to {company}", companies[company])

            st.subheader(" AI Performance Analysis")

        if score >= 85:
            st.success(" Excellent! You are placement ready.")
        elif score >= 70:
            st.info(" Good profile. Improve a few skills to target top companies.")
        else:
            st.warning("⚠️ Focus on improving technical skills and aptitude.")

            st.subheader(" Skill Readiness")

            python_score = min(score + 5, 100)
            sql_score = min(score, 100)
            communication_score = max(score - 10, 0)
            aptitude_score = max(score - 15, 0)

            st.write("Python")
            st.progress(int(python_score))

            st.write("SQL")
            st.progress(int(sql_score))

            st.write("Communication")
            st.progress(int(communication_score))

            st.write("Aptitude")
            st.progress(int(aptitude_score))

            st.subheader("🏆 Achievement Badge")

            if score >= 85:
                st.success(" Gold Candidate")
            elif score >= 70:
                st.success(" Silver Candidate")
            else:
                st.info(" Rising Candidate")

                st.subheader("Placement Readiness")

                st.progress(score / 100)
                st.write(f"Overall Readiness: {score}%")

                st.subheader(" Career Description")

            if career[0] == "ML Engineer":
                st.info("""
                ML Engineers build AI models,
                train machine learning algorithms,
                deploy intelligent systems,
                and optimize AI solutions.
                """)

            elif career[0] == "Data Scientist":
                st.info("""
                Data Scientists analyze data,
                build prediction models,
                and generate business insights.
                """)

            else:
                st.info("""
                Software Engineers design,
                develop and maintain software
                applications using modern technologies.
                """)

        st.subheader(" Career Growth Roadmap")

        roadmaps = {
            "ML Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "TensorFlow / PyTorch",
            "MLOps",
            "Cloud Deployment"
        ],
            "Data Scientist": [
            "Python",
            "SQL",
            "Statistics",
            "Machine Learning",
            "Power BI",
            "Big Data"
        ],
            "Software Engineer": [
            "DSA",
            "Java / Python",
            "DBMS",
            "System Design",
            "Projects",
            "Mock Interviews"
        ]
    }
        st.subheader(" Interview Questions")

        if career[0] == "ML Engineer":
            questions = [
                "What is Machine Learning?",
                "Difference between Supervised and Unsupervised Learning?",
                "Explain Overfitting.",
                "What is TensorFlow?",
                "What is Gradient Descent?"
            ]       

        elif career[0] == "Data Scientist":
            questions = [
                "What is Data Cleaning?",
                "Explain Pandas.",
                "Difference between Mean and Median?",
                "What is Regression?",
                "Explain SQL Joins."
            ]

        else:
            questions = [
                "Explain OOP.",
                "Difference between List and Tuple.",
                "What is DBMS?",
                "Explain DSA.",
                "Difference between GET and POST."
            ]

        for q in questions:
            st.write("", q)
        st.subheader(" AI Suggestions")

        if score >= 85:
            st.success("You are ready for top product companies like Google, Microsoft and Amazon.")

        elif score >= 70:
            st.info("Improve DSA, projects and aptitude to target better placements.")

        else:
            st.warning("Focus on Python, SQL, Projects and Communication Skills.")
        

        if career[0] in roadmaps:
            for step in roadmaps[career[0]]:
                st.checkbox(step, value=False, key=step)
                

        st.subheader(" Daily Interview Goal")

        st.info("""
        ✔ Solve 2 Coding Problems

        ✔ Learn 1 New Concept

        ✔ Revise SQL
                    
        ✔ Practice Aptitude (30 Minutes)

        ✔ Mock Interview
        """)

        if career[0] in roadmaps:
            

                st.subheader(
                " Personalized Learning Roadmap"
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
        id="wq2o98"
        st.subheader(
            " Sample Interview Questions"
        )

        if career[0] == "ML Engineer":
            st.write("1. What is Overfitting?")
            st.write("2. Explain Random Forest.")
            st.write("3. Difference between AI and ML?")

        elif career[0] == "Data Scientist":
            st.write("1. What is a Data Pipeline?")
            st.write("2. Explain Regression.")
            st.write("3. What is Feature Engineering?")

        else:
            st.write("1. Explain Python OOP concepts.")
            st.write("2. What are SQL Joins?")
            st.write("3. Explain your projects.")

        st.subheader(
            " Recommended Courses"
        )
        st.subheader(" Recommended Courses")

        if career[0] == "ML Engineer":
            st.markdown("- [Machine Learning by Andrew Ng](https://www.coursera.org/learn/machine-learning)")
            st.markdown("- [Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning)")
            st.markdown("- [Python for Everybody](https://www.coursera.org/specializations/python)")

        elif career[0] == "Data Scientist":
            st.markdown("- [IBM Data Science Professional Certificate](https://www.coursera.org/professional-certificates/ibm-data-science)")
            st.markdown("- [Data Analysis with Python](https://www.freecodecamp.org/learn/data-analysis-with-python/)")

        else:
            st.markdown("- [Python Programming](https://www.freecodecamp.org/learn)")
            st.markdown("- [SQL Tutorial](https://www.w3schools.com/sql/)")

            st.write("- Machine Learning by Andrew Ng")
            st.write("- Python for Everybody")
            st.write("- SQL for Data Science")
        import plotly.graph_objects as go

        fig = go.Figure()

        fig.add_trace(go.Scatterpolar(
            r=[
                python_skill*10,
                sql_skill*10,
                ml_skill*10,
                dl_skill*10,
                communication
            ],
            theta=[
                "Python",
                "SQL",
                "ML",
                "DL",
                "Communication"
            ],
            fill="toself"
        ))

        st.subheader(" Skill Radar")

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader(
            " Score Visualization"
        )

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
        pdf_file = create_pdf(
          name,
          email,
          college,
          career[0],
          score,
        ats_score
        )

        with open(pdf_file, "rb") as file:
            st.download_button(
                " Download PDF Report",
            file,
            file_name="TwinMind_Report.pdf",
            mime="application/pdf"
            )

        if st.button(" Send Report to Email"):
            try:
                send_email(email, pdf_file)
                st.success("Email sent successfully!")
            except Exception as e:
                st.error(f"Error: {e}")
        
        report = f"""
        TwinMind AI Report

        Student Name: {name}
        Email: {email}
        College: {college}

        Predicted Career: {career[0]}
        Placement Score: {score}%
        ATS Score: {ats_score}%

        Missing Skills:
        {', '.join(missing) if missing else 'None'}
        """
        st.download_button(
            " Download Report",
            report,
            file_name="TwinMind_Report.txt"
        )

        c.execute(
            "INSERT INTO history VALUES (?,?,?,?)",
            (
                name,
                email,
                career[0],
                score
            )
        )
        

        conn.commit()

elif page == "History":

    st.header("Prediction History")

    df = pd.read_sql_query(
        "SELECT * FROM history",
        conn
    )

    st.dataframe(df)

    if len(df) > 0:

        col1, col2, col3 = st.columns(3)

        col1.metric(
            " Total Students",
            len(df)
        )

        col2.metric(
            " Average Score",
            f"{int(df['score'].mean())}%"
        )

        col3.metric(
            " Highest Score",
            f"{df['score'].max()}%"
        )

        st.subheader(
            "Career Distribution"
        )

        fig = px.pie(
            df,
            names="career"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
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

        st.download_button(
            "📥 Download History",
            df.to_csv(index=False),
            file_name="history.csv"
        )

elif page == "About":

    st.header("About TwinMind AI")

    st.write("""
    TwinMind AI is an AI-powered Career Prediction and Placement Readiness System developed using Machine Learning.

    Key Features:
    ✅ Career Prediction
    ✅ ATS Resume Analyzer
    ✅ Placement Readiness Score
    ✅ AI Skill Recommendations
    ✅ Personalized Learning Roadmap
    ✅ Career Description
    ✅ Recommended Companies
    ✅ Interview Questions
    ✅ Course Recommendations
    ✅ PDF Report Generation
    ✅ Prediction History Dashboard

    Technologies Used:
    • Python
    • Streamlit
    • Scikit-learn
    • SQLite
    • Plotly
    • PyPDF2
    • ReportLab
    """)

conn.close()
st.markdown("---")

st.markdown("""
<div style="text-align:center;color:gray">

Developed by <b>Milind</b><br>

TwinMind AI 

</div>
""", unsafe_allow_html=True)
