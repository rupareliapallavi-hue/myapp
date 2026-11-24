import streamlit as st  
st.title("Table Generator")
number=st.number_input("input number")  
if st.button("answer"):
    for j in range (1,11):
        n=0
        n=number*j
        st.write(f" {number} * {j} = {n} ")
