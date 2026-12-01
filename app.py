import streamlit as st

st.title("My First Streamlit Page")
name = st.text_input("Enter your name")
if name:
    st.success(f"Hello, {name}!")
