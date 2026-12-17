import streamlit as st
import pandas as pd

rollno_df = pd.read_csv("rollno.csv")

st.title("attendance")
st.caption("fil the details below!!")

id = st.number_input("attendance id", min_value=100)
rollno = st.bigint_input("rollno")
name = st.text.input("student name")

if st.button("add attendance"):
    if id and rollno :
        new_rollno = pd.DataFrame({
            'id':[id],
            'rollno': [rollno],
            'name':[name]
        }) 
    
        rollno_df = pd.concat([new_rollno,rollno_df],ignore_index= True)
        rollno_df.to_csv('attendance.csv')
    else:
        st.error("please fill all the details")
        