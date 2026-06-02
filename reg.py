import streamlit as st

st.set_page_config(page_title="Student App")

st.title("Student Registration")

name = st.text_input("Enter Name")
age = st.number_input("Enter Age")

course = st.selectbox(
    "Select Course",
    ["Python","AI","Data Science"]
)

if st.button("Submit"):
    st.success("Registration Successful")
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Course:", course)