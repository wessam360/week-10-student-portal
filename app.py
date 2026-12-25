import streamlit as st

from utils.database import create_table
from components.sidebar import show_sidebar
from views.dashboard import show_dashboard
from views.students import show_students
from views.reports import show_reports

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)
create_table()

page = show_sidebar()

if page == "Dashboard":
    show_dashboard()

elif page == "Students":
    show_students()

elif page == "Reports":
    show_reports()

