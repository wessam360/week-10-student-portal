import streamlit as st
import pandas as pd
from pathlib import Path

DATA_FILE = Path("data/students.csv")
SUBJECTS = ["Mathematics", "English", "Physics", "Computer"]

def load_students():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["student_id", "name", "roll_number", "class", *SUBJECTS])

def save_students(df):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_FILE, index=False)

def show_students():
    st.title("Students")
    df = load_students()

    tab1, tab2, tab3 = st.tabs(["Add Student", "View Students", "Manage Marks"])

    # --- ADD ---
    with tab1:
        with st.form("add_student"):
            name = st.text_input("Student name")
            roll = st.text_input("Roll number")
            class_name = st.selectbox("Class", ["8", "9", "10", "11", "12"])
            marks = {}
            for subject in SUBJECTS:
                marks[subject] = st.number_input(subject, min_value=0, max_value=100, value=0)
            submitted = st.form_submit_button("Save student")

            if submitted:
                if not name.strip() or not roll.strip():
                    st.error("Name and roll number are required.")
                elif roll.strip() in df["roll_number"].astype(str).values:
                    st.error("This roll number already exists.")
                else:
                    new_row = {
                        "student_id": int(df["student_id"].max()) + 1 if not df.empty else 1,
                        "name": name.strip(),
                        "roll_number": roll.strip(),
                        "class": class_name,
                        **marks
                    }
                    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                    save_students(df)
                    st.success("Student added successfully.")
                    st.rerun()

    # --- VIEW ---
    with tab2:
        search = st.text_input("Search by name")
        classes = ["All"] + sorted(df["class"].astype(str).unique()) if not df.empty else ["All"]
        selected_class = st.selectbox("Filter by Class", classes)

        view = df.copy()
        if search:
            view = view[view["name"].str.contains(search, case=False, na=False)]
        if selected_class != "All":
            view = view[view["class"].astype(str) == selected_class]

        st.dataframe(view, use_container_width=True)

    # --- EDIT / DELETE ---
    with tab3:
        if df.empty:
            st.info("No students found. Add students first.")
            return

        selected_roll = st.selectbox("Select Roll Number", df["roll_number"].astype(str).tolist())
        row = df[df["roll_number"].astype(str) == selected_roll].iloc[0]

        with st.form("edit_student"):
            new_name = st.text_input("Student name", value=str(row["name"]))
            new_class = st.selectbox("Class", ["8", "9", "10", "11", "12"], index=["8","9","10","11","12"].index(str(row["class"])))
            new_marks = {}
            for subject in SUBJECTS:
                new_marks[subject] = st.number_input(subject, min_value=0, max_value=100, value=int(row[subject]))
            update = st.form_submit_button("Update student")

            if update:
                idx = df[df["roll_number"].astype(str) == selected_roll].index[0]
                df.loc[idx, "name"] = new_name.strip()
                df.loc[idx, "class"] = new_class
                for subject in SUBJECTS:
                    df.loc[idx, subject] = new_marks[subject]
                save_students(df)
                st.success("Student updated successfully.")
                st.rerun()

        st.divider()
        st.subheader("Delete Student")
        confirm = st.checkbox(f"Confirm delete {row['name']} ({selected_roll})")
        if st.button("Delete"):
            if confirm:
                df = df[df["roll_number"].astype(str) != selected_roll]
                save_students(df)
                st.success("Student deleted successfully.")
                st.rerun()
            else:
                st.warning("Please tick confirm checkbox first.")