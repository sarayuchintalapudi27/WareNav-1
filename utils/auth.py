import streamlit as st

def require_login():

    if "user" not in st.session_state:

        st.warning("Please Login First")
        st.stop()


def require_role(allowed_roles):

    require_login()

    if st.session_state["role"] not in allowed_roles:

        st.error("Access Denied")

        st.stop()