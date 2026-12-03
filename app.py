
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="Student Analytics Pro",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}
h1, h2, h3 {
    color: #172554;
}
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.title("🎓 Student Performance Analytics")
st.write("Professional Student Data Monitoring Dashboard")

# ---------------- DATA GENERATION ----------------

@st.cache_data
def generate_data():

    np.random.seed(42)

    students = 200

    data = pd.DataFrame({
        "Student_ID": range(1, students + 1),
        "Name": [f"Student {i}" for i in range(1, students + 1)],
        "Department": np.random.choice(
            ["Computer Science", "IT", "Business", "Engineering"],
            students
        ),
        "Attendance": np.random.randint(50, 101, students),
        "Math": np.random.randint(35, 101, students),
        "English": np.random.randint(35, 101, students),
        "Science": np.random.randint(35, 101, students)
    })

    data["Average"] = data[
        ["Math", "English", "Science"]
    ].mean(axis=1).round(2)

    data["Result"] = np.where(
        data["Average"] >= 50,
        "Pass",
        "Fail"
    )

    return data


df = generate_data()

# ---------------- SIDEBAR ----------------

st.sidebar.title("Dashboard Settings")

department = st.sidebar.selectbox(
    "Select Department",
    ["All"] + sorted(df["Department"].unique().tolist())
)

if department != "All":
    filtered_df = df[df["Department"] == department]
else:
    filtered_df = df.copy()

# ---------------- KPI SECTION ----------------

st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

total_students = len(filtered_df)

average_score = (
    filtered_df["Average"].mean()
    if total_students else 0
)

pass_rate = (
    (filtered_df["Result"] == "Pass").mean() * 100
    if total_students else 0
)

attendance = (
    filtered_df["Attendance"].mean()
    if total_students else 0
)

col1.metric("Total Students", total_students)

col2.metric(
    "Average Score",
    f"{average_score:.2f}%"
)

col3.metric(
    "Pass Rate",
    f"{pass_rate:.1f}%"
)

col4.metric(
    "Attendance",
    f"{attendance:.1f}%"
)

st.divider()

# ---------------- CHARTS ----------------

left, right = st.columns(2)

with left:

    st.subheader("Department Distribution")

    department_data = filtered_df[
        "Department"
    ].value_counts().reset_index()

    department_data.columns = [
        "Department",
        "Students"
    ]

    fig1 = px.pie(
        department_data,
        names="Department",
        values="Students",
        hole=0.45,
        title="Students by Department"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with right:

    st.subheader("Subject Performance")

    subject_data = pd.DataFrame({
        "Subject": ["Math", "English", "Science"],
        "Average Score": [
            filtered_df["Math"].mean(),
            filtered_df["English"].mean(),
            filtered_df["Science"].mean()
        ]
    })

    fig2 = px.bar(
        subject_data,
        x="Subject",
        y="Average Score",
        color="Subject",
        title="Average Subject Scores"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ---------------- PERFORMANCE ANALYSIS ----------------

st.subheader("Student Performance Analysis")

fig3 = px.histogram(
    filtered_df,
    x="Average",
    nbins=15,
    color="Result",
    title="Student Score Distribution"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ---------------- DATA TABLE ----------------

st.subheader("Student Records")

search = st.text_input("Search Student Name")

display_df = filtered_df.copy()

if search:
    display_df = display_df[
        display_df["Name"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

# ---------------- DOWNLOAD ----------------

csv = display_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Student Report",
    data=csv,
    file_name="student_report.csv",
    mime="text/csv"
)

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Student Performance Analytics | Built with Python, "
    "Pandas, NumPy, Plotly and Streamlit"
)
