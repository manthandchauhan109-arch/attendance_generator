import os
import streamlit as st
import pandas as pd

CSV_FILE = "student.csv"
COLUMNS = ["name", "address", "phone", "email"]


def load_students():
    """Read existing student data; return an empty table if the file is missing/empty."""
    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        return pd.read_csv(CSV_FILE, dtype=str)  # dtype=str keeps phone numbers intact
    return pd.DataFrame(columns=COLUMNS)


student_df = load_students()

# Display a title and description
st.title("Add new student")
st.write("Please fill out the form below to add a new student.")

# Create input fields for student data
student_name = st.text_input("Student name")
student_address = st.text_area("Student address")
student_email = st.text_input("Student email")
student_phone = st.text_input("Student phone number")

# Check if the user has submitted the form
if st.button("Add student"):
    # Check that the required fields are not empty
    if student_name.strip() and student_email.strip() and student_phone.strip():
        # Create a new student row
        new_student = pd.DataFrame({
            "name": [student_name.strip()],
            "address": [student_address.strip()],
            "phone": [student_phone.strip()],
            "email": [student_email.strip()],
        })

        # Concatenate the new student with the existing data
        student_df = pd.concat([student_df, new_student], ignore_index=True)

        # Save the updated data back to the CSV file
        student_df.to_csv(CSV_FILE, index=False)

        # Show success message
        st.success("Student added successfully")

        # Show the updated student list
        st.dataframe(student_df)
    else:
        st.error("Please fill in name, email and phone before submitting.")
