import streamlit as st

# Page files must be in the same folder as main.py
add_student = st.Page(
    page="add_student.py",
    title="Add student",
    icon="🙍‍♂️",
    default=True,
)

generate_attendance = st.Page(
    page="generat_attendance.py",
    title="Generate attendance",
    icon="📝",
)

pg = st.navigation(
    {
        "Student": [add_student],
        "Attendance": [generate_attendance],
    }
)
pg.run()
