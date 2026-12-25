import streamlit as st

def show_sidebar():

    st.sidebar.title("Student Portal")

    page = st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Students", "Reports"]
    )

    return page
