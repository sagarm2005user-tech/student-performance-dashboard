import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Dashboard")
st.write("Welcome to my data analytics project!")

if "students" not in st.session_state:
    st.session_state.students = [
        {"Name": "Rahul", "Marks": 85},
        {"Name": "Priya", "Marks": 92},
        {"Name": "Amit", "Marks": 76},
        {"Name": "Sneha", "Marks": 95},
        {"Name": "Karan", "Marks": 68}
    ]

st.header("➕ Add New Student")

with st.form("student_form"):
    name = st.text_input("Student Name")
    marks = st.number_input(
        "Enter Marks",
        min_value=0,
        max_value=100,
        value=50
    )

    submit = st.form_submit_button("Add Student")

    if submit:
        if name.strip():
            st.session_state.students.append({
                "Name": name.strip(),
                "Marks": marks
            })
            st.success("Student added successfully!")
        else:
            st.error("Please enter a student name.")
            
df = pd.DataFrame(st.session_state.students)

st.header("📊 Performance Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(df))
col2.metric("Average Marks", round(df["Marks"].mean(), 2))
col3.metric("Highest Marks", df["Marks"].max())
st.header("📋 Student Records")
st.dataframe(df, use_container_width=True)
st.header("📈 Student Performance")
st.bar_chart(df.set_index("Name"))

st.success("Dashboard is running successfully!
