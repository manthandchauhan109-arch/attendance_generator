import streamlit as st
import pandas as pd

#read existig student data
student_df = pd.read_csv("student.csv")

#display a title and description
st.title("add new student")
st.write("please fill out the from below to add a new student.")

#create input fields for student data
student_name = st.text_input("student name")
student_address = st.text_area("student address")
student_email = st.text_input("student email")
student_phone = st.text_input("student phone number")

#check if the user has submitted the from
if st.button("add student"):
    #check if the fields are not empty
    if student_name and student_email and student_phone:
        #create a new student dictionary
        new_student = pd.DataFrame({
            "name" : [student_name],
            "address" : [student_address],
            "phone" : [student_phone],
            "email" : [student_email]
        })
        
        #concatenate the new student data with the existing dataframe
        student_df = pd.concat([student_df, new_student], ignore_index=True)
        
        #save the update dataframe back to the csv file
        student_df.to_csv("student.scv.", index = False)
        
        #show succes message
        st.success("customer addes successfully")
        
        #optionally, show the updated student list
        st.write (student_df)
    else:
        st.error("please fill all before submitting.")