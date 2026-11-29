import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Dashboard")
st.write("Welcome to my first data analytics project!")

# Student data
data = {
    "Name": ["Rahul", "Priya", "Amit", "Sneha", "Karan"],
    "Marks": [85, 92, 76, 95, 68]
}

df = pd.DataFrame(data)

# Dashboard metrics
st.header("Performance Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(df))
col2.metric("Average Marks", round(df["Marks"].mean(), 2))
col3.metric("Highest Marks", df["Marks"].max())

# Student table
st.header("Student Records")
st.dataframe(df, use_container_width=True)

# Chart
st.header("Student Performance Chart")
st.bar_chart(df.set_index("Name"))

st.success("Dashboard created successfully!")
