import plotly.express as px
import streamlit as st

from components.header import show_header
from pages.students import SUBJECTS, load_students


def show_dashboard():
    show_header("Dashboard")
    df = load_students()
    if df.empty:
        st.info("No students found. Add students first.")
        return

    classes = ["All"] + sorted(df["class"].unique(), key=int)
    selected = st.selectbox("Class", classes)
    view = df if selected == "All" else df[df["class"] == selected]
    percentage = view[SUBJECTS].sum(axis=1) / 400 * 100

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Students", len(view))
    c2.metric("Classes", view["class"].nunique())
    c3.metric("Average %", f"{percentage.mean():.1f}%")
    c4.metric("Passing (50%+)", int((percentage >= 50).sum()))

    enrollment = view.groupby("class").size().reset_index(name="students")
    chart = px.bar(enrollment, x="class", y="students", title="Students by Class")
    chart.update_xaxes(type="category",
                       categoryorder="array", categoryarray=classes[1:])
    st.plotly_chart(chart, width="stretch")

    averages = view[SUBJECTS].mean().rename_axis("subject").reset_index(name="average_marks")
    st.plotly_chart(
        px.bar(averages, x="subject", y="average_marks",
               title="Average Marks by Subject", range_y=[0, 100]),
        width="stretch",
    )
