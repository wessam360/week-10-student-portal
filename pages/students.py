from pathlib import Path

import pandas as pd
import streamlit as st

from components.header import show_header

DATA_FILE = Path("data/students.csv")
SUBJECTS = ["Mathematics", "English", "Physics", "Computer"]
COLUMNS = ["student_id", "name", "roll_number", "class", *SUBJECTS]
CLASSES = ["8", "9", "10", "11", "12"]


def load_students():
    if DATA_FILE.exists() and DATA_FILE.stat().st_size > 0:
        return pd.read_csv(DATA_FILE, dtype={"roll_number": str, "class": str})
    return pd.DataFrame(columns=COLUMNS)


def save_students(df):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_FILE, index=False)


def roll_exists(df, roll):
    return roll.lower() in df["roll_number"].astype(str).str.lower().values


def add_student(df):
    # A new form number gives empty fields after a successful save
    number = st.session_state.get("form_number", 0)
    with st.form(f"add_student_{number}"):
        name = st.text_input("Student name").strip()
        roll = st.text_input("Roll number").strip()
        class_name = st.selectbox("Class", CLASSES)
        marks = {s: st.number_input(s, 0, 100, 0) for s in SUBJECTS}
        submitted = st.form_submit_button("Save student")

    if submitted:
        if not name or not roll:
            st.error("Name and roll number are required.")
        elif roll_exists(df, roll):
            st.error("This roll number already exists.")
        else:
            new_id = 1 if df.empty else int(df["student_id"].max()) + 1
            row = {"student_id": new_id, "name": name, "roll_number": roll,
                   "class": class_name, **marks}
            save_students(pd.concat([df, pd.DataFrame([row])], ignore_index=True))
            st.session_state["form_number"] = number + 1
            st.session_state["message"] = "Student added."
            st.rerun()


def view_students(df):
    search = st.text_input("Search by name")
    classes = ["All"] + sorted(df["class"].unique(), key=int)
    selected = st.selectbox("Filter by class", classes)

    view = df
    if search:
        view = view[view["name"].str.contains(search, case=False, regex=False)]
    if selected != "All":
        view = view[view["class"] == selected]
    st.dataframe(view, hide_index=True, width="stretch")


def pick_student(df, label, key):
    names = dict(zip(df["roll_number"], df["name"]))
    return st.selectbox(label, list(names), key=key,
                        format_func=lambda r: f"{r} - {names[r]}")


def edit_student(df):
    roll = pick_student(df, "Select student to edit", "edit_select")
    index = df[df["roll_number"] == roll].index[0]
    student = df.loc[index]
    class_options = CLASSES if student["class"] in CLASSES else CLASSES + [student["class"]]

    with st.form(f"edit_{roll}"):
        name = st.text_input("Student name", student["name"]).strip()
        new_roll = st.text_input("Roll number", roll).strip()
        class_name = st.selectbox("Class", class_options,
                                  index=class_options.index(student["class"]))
        marks = {s: st.number_input(s, 0, 100, int(student[s])) for s in SUBJECTS}
        submitted = st.form_submit_button("Update student")

    if submitted:
        if not name or not new_roll:
            st.error("Name and roll number are required.")
        elif roll_exists(df.drop(index), new_roll):
            st.error("This roll number already exists.")
        else:
            values = {"name": name, "roll_number": new_roll,
                      "class": class_name, **marks}
            for column, value in values.items():
                df.loc[index, column] = value
            save_students(df)
            st.session_state["message"] = "Student updated."
            st.rerun()


def delete_student(df):
    roll = pick_student(df, "Select student to delete", "delete_select")
    confirm = st.checkbox(f"Yes, permanently delete {roll}", key=f"confirm_{roll}")
    if st.button("Delete student", disabled=not confirm):
        save_students(df[df["roll_number"] != roll])
        st.session_state["message"] = "Student deleted."
        st.rerun()


def show_students():
    show_header("Students")
    if "message" in st.session_state:
        st.success(st.session_state.pop("message"))

    df = load_students()
    add_tab, view_tab, edit_tab, delete_tab = st.tabs(["Add", "View", "Edit", "Delete"])

    with add_tab:
        add_student(df)

    if df.empty:
        for tab in (view_tab, edit_tab, delete_tab):
            tab.info("No students found. Add a student first.")
        return

    with view_tab:
        view_students(df)
    with edit_tab:
        edit_student(df)
    with delete_tab:
        delete_student(df)
