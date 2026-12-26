import streamlit as st
import pandas as pd
from pathlib import Path

DATA_FILE = Path("data/students.csv")
SUBJECTS = ["Mathematics", "English", "Physics", "Computer"]

def load_students():
    if DATA_FILE.exists():
        try:
            return pd.read_csv(DATA_FILE, dtype={"roll_number": str, "class": str})
        except Exception:
            pass
    return pd.DataFrame(columns=["student_id", "name", "roll_number", "class"] + SUBJECTS)

def save_students(df):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_FILE, index=False)

def show_students():
    st.title("Students")
    df = load_students()
    st.subheader("Add Student")
    with st.form("add_student"):
        name = st.text_input("Student name")
        roll = st.text_input("Roll number")
        class_name = st.selectbox("Class", ["8", "9", "10", "11", "12"])
        marks = {}
        for subject in SUBJECTS:
            marks[subject] = st.number_input(subject, min_value=0, max_value=100, value=0)
        if st.form_submit_button("Save student"):
            if not name.strip() or not roll.strip():
                st.error("Name and roll number are required.")
            elif roll.strip() in df["roll_number"].astype(str).values:
                st.error("This roll number already exists.")
            else:
                new_id = int(df["student_id"].max()) + 1 if not df.empty else 1
                new_row = {"student_id": new_id, "name": name.strip(), "roll_number": roll.strip(), "class": class_name, **marks}
                df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                save_students(df)
                st.success("Student added successfully.")
                st.rerun()
    st.subheader("View Students")
    if df.empty:
        st.info("No students found. Add students first.")
        return
    search = st.text_input("Search by name")
    selected_class = st.selectbox("Filter by class", ["All"] + sorted(df["class"].astype(str).unique()))
    view = df.copy()
    if search:
        view = view[view["name"].str.contains(search, case=False, na=False)]
    if selected_class != "All":
        view = view[view["class"].astype(str) == selected_class]
    st.dataframe(view, use_container_width=True)
    st.subheader("Edit / Delete Student")
    selected_roll = st.selectbox("Select roll number", df["roll_number"].astype(str).tolist())
    row = df[df["roll_number"].astype(str) == selected_roll].iloc[0]
    with st.form("edit_student"):
        new_name = st.text_input("Name", value=str(row["name"]))
        new_class = st.selectbox("Class", ["8", "9", "10", "11", "12"], index=["8", "9", "10", "11", "12"].index(str(row["class"])))
        new_marks = {}
        for subject in SUBJECTS:
            new_marks[subject] = st.number_input(subject, min_value=0, max_value=100, value=int(row[subject]))
        if st.form_submit_button("Update student"):
            idx = df[df["roll_number"].astype(str) == selected_roll].index[0]
            df.loc[idx, "name"] = new_name.strip()
            df.loc[idx, "class"] = new_class
            for subject in SUBJECTS:
                df.loc[idx, subject] = new_marks[subject]
            save_students(df)
            st.success("Student updated successfully.")
            st.rerun()
    confirm = st.checkbox("I confirm I want to delete this student")
    if st.button("Delete student"):
        if confirm:
            save_students(df[df["roll_number"].astype(str) != selected_roll])
            st.success("Student deleted successfully.")
            st.rerun()
        else:
            st.warning("Please tick the confirmation box first.")