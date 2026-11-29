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

st.header("Add New Student")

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
st.header("Upload Excel File")

uploaded_file = st.file_uploader(
    "Choose your student Excel file",
    type=["xlsx"]
)

if uploaded_file is not None:
    try:
        excel_df = pd.read_excel(uploaded_file)

        if not {"Name", "Marks"}.issubset(excel_df.columns):
            st.error("Excel must contain Name and Marks columns.")
        elif excel_df.empty:
            st.warning("Excel file is empty.")
        else:
            excel_df["Marks"] = pd.to_numeric(
                excel_df["Marks"], errors="coerce"
            )

            excel_df = excel_df.dropna(
                subset=["Name", "Marks"]
            )

            if excel_df.empty or not excel_df["Marks"].between(0, 100).all():
                st.error("Please check your student names and marks (0-100).")
            else:
                df = excel_df
                st.success("Excel file uploaded successfully!")

    except Exception:
        st.error("Unable to read this Excel file.")

st.header("Performance Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(df))
col2.metric("Average Marks", round(df["Marks"].mean(), 2))
col3.metric("Highest Marks", df["Marks"].max())

st.header("Search Students")

search = st.text_input("Enter student name")

filtered_df = df[
    df["Name"].str.contains(search, case=False, na=False)
]

st.dataframe(filtered_df, use_container_width=True)

st.header("Filter by Marks")

minimum = st.slider(
    "Select minimum marks",
    min_value=0,
    max_value=100,
    value=50
)

result = df[df["Marks"] >= minimum]

st.write("Students matching your filter")
st.dataframe(result, use_container_width=True)

st.header("Student Performance")
st.bar_chart(df.set_index("Name"))

st.success("Dashboard is running successfully!")

