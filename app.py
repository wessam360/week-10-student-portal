import streamlit as st
from components.sidebar import show_sidebar
from pages.dashboard import show_dashboard
from pages.students import show_students
from pages.reports import show_reports

st.set_page_config(
    page_title="Student Management",
    page_icon="🎓",
    layout="wide"
)

page = show_sidebar()

if page == "Dashboard":
    show_dashboard()
elif page == "Students":
    show_students()
elif page == "Reports":
    show_reports()