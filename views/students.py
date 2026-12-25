import streamlit as st
import pandas as pd

from utils.database import (
    add_student,
    get_students,
    update_student,
    delete_student
)


def show_students():

    st.title("Students Management")
    st.write("Add, search, edit and manage student records.")

    st.divider()

    st.subheader("Add New Student")

    with st.form("student_form"):

        name = st.text_input("Student Name")
        roll_no = st.text_input("Roll Number")

        course = st.selectbox(
            "Select Course",
            ["BS Computer Science", "BS IT", "BBA", "Other"]
        )

        email = st.text_input("Email Address")

        submit = st.form_submit_button("Add Student")

        if submit:

            if name.strip() and roll_no.strip() and email.strip():

                success = add_student(
                    name.strip(),
                    roll_no.strip(),
                    course,
                    email.strip()
                )

                if success:
                    st.success("Student added successfully!")
                    st.rerun()

                else:
                    st.error("This Roll Number already exists!")

            else:
                st.warning("Please fill all fields.")

    st.divider()

    st.subheader("Search Students")

    search = st.text_input("Search by name or roll number")

    students = get_students()

    if students:

        df = pd.DataFrame(
            students,
            columns=["ID", "Name", "Roll Number", "Course", "Email"]
        )

        if search:

            df = df[
                df["Name"].str.contains(
                    search, case=False, na=False
                )
                |
                df["Roll Number"].str.contains(
                    search, case=False, na=False
                )
            ]

        st.dataframe(
            df,
            use_container_width=True
        )

    else:
        st.info("No students found.")

    st.divider()

    st.subheader("Edit Student Details")

    if students:

        student_options = {
            student[0]: f"{student[1]} ({student[2]})"
            for student in students
        }

        selected_id = st.selectbox(
            "Select Student to Edit",
            options=list(student_options.keys()),
            format_func=lambda x: student_options[x],
            key="edit_student_select"
        )

        selected_student = next(
            student for student in students
            if student[0] == selected_id
        )

        with st.form("edit_student_form"):

            edit_name = st.text_input(
                "Student Name",
                value=selected_student[1]
            )

            edit_roll = st.text_input(
                "Roll Number",
                value=selected_student[2]
            )

            courses = [
                "BS Computer Science",
                "BS IT",
                "BBA",
                "Other"
            ]

            current_course = selected_student[3]

            if current_course not in courses:
                courses.append(current_course)

            edit_course = st.selectbox(
                "Course",
                courses,
                index=courses.index(current_course)
            )

            edit_email = st.text_input(
                "Email Address",
                value=selected_student[4]
            )

            update_button = st.form_submit_button(
                "Update Student"
            )

            if update_button:

                if (
                    edit_name.strip()
                    and edit_roll.strip()
                    and edit_email.strip()
                ):

                    success = update_student(
                        selected_id,
                        edit_name.strip(),
                        edit_roll.strip(),
                        edit_course,
                        edit_email.strip()
                    )

                    if success:
                        st.success("Student updated successfully!")
                        st.rerun()

                    else:
                        st.error("This Roll Number already exists!")

                else:
                    st.warning("Please fill all fields.")

    else:
        st.info("No students available to edit.")

    st.divider()

    st.subheader("Delete Student")

    if students:

        roll_numbers = [
            student[2] for student in students
        ]

        selected = st.selectbox(
            "Select Roll Number to Delete",
            roll_numbers
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this student."
        )

        if st.button("Delete Student"):

            if confirm_delete:

                delete_student(selected)

                st.success("Student deleted successfully!")
                st.rerun()

            else:
                st.warning("Please confirm before deleting.")

    else:
        st.info("No student available to delete.")
