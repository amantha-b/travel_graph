import streamlit as st

st.set_page_config(page_title="HTML Test", layout="wide")

st.markdown(
    "<h1 style='color:#2563EB; font-family: system-ui, sans-serif;'>"
    "If this is big blue text, HTML works 🎉"
    "</h1>",
    unsafe_allow_html=True,
)
