from io import BytesIO

import pandas as pd
import streamlit as st

from components.header import show_header
from pages.students import SUBJECTS, load_students


def show_reports():
    show_header("Reports")
    df = load_students()
    if df.empty:
        st.info("No student records available.")
        return

    classes = ["All"] + sorted(df["class"].unique(), key=int)
    selected_class = st.selectbox("Class", classes)
    subject = st.selectbox("Subject", ["All"] + SUBJECTS)

    filtered = df.copy()
    if selected_class != "All":
        filtered = filtered[filtered["class"] == selected_class]

    if subject == "All":
        filtered["total_marks"] = filtered[SUBJECTS].sum(axis=1)
        filtered["percentage"] = filtered["total_marks"] / 400 * 100
    else:
        filtered = filtered[["student_id", "name", "roll_number", "class", subject]]

    st.dataframe(filtered, hide_index=True, width="stretch")

    st.download_button(
        "Download CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="student_report.csv",
        mime="text/csv",
    )

    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        filtered.to_excel(writer, index=False, sheet_name="Student Report")
    st.download_button(
        "Download Excel",
        data=buffer.getvalue(),
        file_name="student_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
