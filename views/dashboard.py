import streamlit as st

from utils.database import get_students
from utils.csv_handler import load_students_csv


def show_dashboard():

    st.title("Student Dashboard")
    st.write("Welcome to Student Management System!")

    st.divider()

    students = get_students()
    total_registered = len(students)

    try:
        academic_df = load_students_csv()

        total_csv = len(academic_df)
        average = academic_df["percentage"].mean()
        highest = academic_df["percentage"].max()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Registered Students",
                total_registered
            )

        with col2:
            st.metric(
                "CSV Students",
                total_csv
            )

        with col3:
            st.metric(
                "Average Percentage",
                f"{average:.2f}%"
            )

        st.divider()

        st.subheader("Academic Performance Overview")

        st.metric(
            "Highest Percentage",
            f"{highest:.2f}%"
        )

        subjects = [
            "Mathematics",
            "English",
            "Physics",
            "Computer"
        ]

        st.subheader("Subject-wise Average Marks")

        subject_averages = academic_df[subjects].mean()

        st.bar_chart(subject_averages)

        st.subheader("Student Performance Status")

        status_report = academic_df["status"].value_counts()

        st.bar_chart(status_report)

    except FileNotFoundError:
        st.error("students.csv file was not found.")

    except Exception as e:
        st.error(f"Unable to load dashboard data: {e}")

    st.divider()

    st.subheader("Student Management Overview")

    st.info(
        "Manage student records, academic performance "
        "and student reports from this portal."
    )

    st.subheader("Quick Actions")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Add Student"):
            st.switch_page("pages/students.py")

    with col2:
        if st.button("View Reports"):
            st.switch_page("pages/reports.py")
