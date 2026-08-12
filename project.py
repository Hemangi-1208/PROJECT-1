import streamlit as st
from database import add_student, get_students

st.title("Student Record Management System")

st.header("Add Student")

name = st.text_input("Enter Name")
age = st.number_input("Enter Age", min_value=1, max_value=100)
course = st.text_input("Enter Course")

if st.button("Add Student"):
    if name and course:
        add_student(name, age, course)
        st.success("Student added successfully!")
    else:
        st.warning("Please enter all details.")

st.header("Student Records")

students = get_students()

if students:
    st.table(students)
else:
    st.info("No student records found.")