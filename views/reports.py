import streamlit as st
import pandas as pd
from io import BytesIO

from utils.database import get_students
from utils.csv_handler import load_students_csv


def show_reports():

    st.title("Student Reports")
    st.write("View student records and academic performance.")

    students = get_students()

    df = pd.DataFrame(
        students,
        columns=["ID", "Name", "Roll Number", "Course", "Email"]
    )

    total = len(df)
    courses = df["Course"].nunique() if total > 0 else 0

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", total)
    col2.metric("Total Courses", courses)
    col3.metric("Registered Records", total)

    st.divider()

    st.subheader("Course-wise Report")

    if total > 0:

        course_report = df["Course"].value_counts()
        st.bar_chart(course_report)

        st.subheader("Student Records")

        st.dataframe(df, use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download CSV Report",
            data=csv,
            file_name="student_report.csv",
            mime="text/csv"
        )

    else:
        st.info("No student records available.")

    st.divider()

    st.header("Academic Performance Report")

    try:

        academic_df = load_students_csv()

        total_csv = len(academic_df)
        average = academic_df["percentage"].mean()
        highest = academic_df["percentage"].max()

        col1, col2, col3 = st.columns(3)

        col1.metric("CSV Students", total_csv)
        col2.metric("Average Percentage", f"{average:.2f}%")
        col3.metric("Highest Percentage", f"{highest:.2f}%")

        st.divider()

        st.subheader("Search and Filter Students")

        search = st.text_input(
            "Search by Name or Roll Number"
        )

        classes = ["All"] + sorted(
            academic_df["class"].astype(str).unique().tolist()
        )

        selected_class = st.selectbox(
            "Filter by Class",
            classes
        )

        filtered_df = academic_df.copy()

        if search:

            filtered_df = filtered_df[
                filtered_df["name"].str.contains(
                    search, case=False, na=False
                )
                |
                filtered_df["roll_number"].astype(str).str.contains(
                    search, case=False, na=False
                )
            ]

        if selected_class != "All":

            filtered_df = filtered_df[
                filtered_df["class"].astype(str) == selected_class
            ]

        # STUDENT MARKS TABLE
        st.subheader("Student Marks and Percentages")

        display_columns = [
            "student_id",
            "name",
            "roll_number",
            "class",
            "Mathematics",
            "English",
            "Physics",
            "Computer",
            "total_marks",
            "percentage",
            "status"
        ]

        st.dataframe(
            filtered_df[display_columns],
            use_container_width=True
        )

        st.caption(
            f"Showing {len(filtered_df)} out of {total_csv} students."
        )

        st.divider()

        st.subheader("Student Performance Chart")

        if not filtered_df.empty:

            chart_df = filtered_df.set_index("name")

            st.bar_chart(chart_df["percentage"])

        else:
            st.info("No performance data available.")

        st.subheader("Subject-wise Average Marks")

        subjects = [
            "Mathematics",
            "English",
            "Physics",
            "Computer"
        ]

        if not filtered_df.empty:

            subject_averages = filtered_df[subjects].mean()

            st.bar_chart(subject_averages)

        else:
            st.info("No subject marks available.")

        st.subheader("Performance Status Report")

        if not filtered_df.empty:

            status_report = filtered_df["status"].value_counts()

            st.bar_chart(status_report)

        else:
            st.info("No performance data available.")

        st.divider()

        excel_buffer = BytesIO()

        filtered_df.to_excel(
            excel_buffer,
            index=False,
            engine="openpyxl"
        )

        st.download_button(
            label="Download Academic Excel Report",
            data=excel_buffer.getvalue(),
            file_name="academic_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    except FileNotFoundError:

        st.error("students.csv file was not found.")

    except Exception as e:

        st.error(f"Unable to load academic report: {e}")
