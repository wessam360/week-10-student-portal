import streamlit as st

def show_sidebar():
    st.sidebar.title("Student Portal")
    return st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Students", "Reports"]
    )