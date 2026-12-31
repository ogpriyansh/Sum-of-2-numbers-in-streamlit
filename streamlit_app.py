import streamlit as st

st.title("Sum of two numbers")

a = st.number_input("Enter the value of a:")
b = st.number_input("Enter the value of b:")

if st.button("Calculate"):
    st.balloons()           
    c = a + b
    st.success(f"The value of c is: {c}")
