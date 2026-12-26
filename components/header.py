import streamlit as st

def show_header(title, subtitle=""):
    st.title(title)
    if subtitle:
        st.write(subtitle)