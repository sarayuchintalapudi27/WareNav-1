
import streamlit as st
import pandas as pd

st.title("🔐 Employee Login")

name = st.text_input(
    "Enter Name"
)

warehouse = st.selectbox(
    "Select Warehouse",
    [
        "Hyderabad Warehouse",
        "Mumbai Warehouse",
        "Delhi Warehouse"
    ]
)

role = st.selectbox(
    "Select Role",
    [
        "Owner",
        "Manager",
        "Employee"
    ]
)

if st.button("Login"):

    st.session_state["user"] = name
    st.session_state["warehouse"] = warehouse
    st.session_state["role"] = role

    st.success(
        "Login Successful"
    )

from utils.theme import apply_theme
apply_theme()