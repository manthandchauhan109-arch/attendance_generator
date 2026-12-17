import streamlit as st 

add_student=st.Page(
    page="add_student.py",
    title="add student",
    icon="🙍‍♂️",
    default=True
    
)

generate_attendance=st.Page(
    page="generat_attendance.py",
    title="generate attendance",
    icon="💵"
)

pg=st.navigation(
    {
        "student":[add_student],
        "attendance":[generate_attendance],
    }
)
pg.run()