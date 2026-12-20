import streamlit as st
from main import show_calculator_ui

st.set_page_config(
    page_title="Business Calculator",
    layout="wide"
)
 

calculator_data = show_calculator_ui()

st.session_state["calculator_data"] = calculator_data


