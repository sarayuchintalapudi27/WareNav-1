import streamlit as st

def require_role(roles):

    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = True
        st.session_state["role"] = "Employee"

    role = st.session_state.get("role")

    if role not in roles:
        st.error("Access Denied")
        st.stop()