import streamlit as st
import plotly.express as px
from pages.students import load_students, SUBJECTS

def show_dashboard():
    st.title("Dashboard")
    df = load_students()
    if df.empty:
        st.info("No students found. Add students first.")
        return
    selected_class = st.selectbox("Class", ["All"] + sorted(df["class"].astype(str).unique()))
    view = df.copy()
    if selected_class != "All":
        view = view[view["class"].astype(str) == selected_class]
    view["percentage"] = view[SUBJECTS].mean(axis=1)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Students", len(view))
    c2.metric("Classes", view["class"].nunique())
    c3.metric("Average %", f"{view['percentage'].mean():.1f}%")
    c4.metric("Passing", int((view["percentage"] >= 50).sum()))
    enrollment = view.groupby(view["class"].astype(str)).size().reset_index(name="students")
    fig = px.bar(enrollment, x="class", y="students", title="Students by Class")
    fig.update_xaxes(type="category")
    st.plotly_chart(fig, use_container_width=True)
    subject_avg = view[SUBJECTS].mean().rename_axis("subject").reset_index(name="average_marks")
    st.plotly_chart(px.bar(subject_avg, x="subject", y="average_marks", title="Average Marks by Subject"), use_container_width=True)





























