import streamlit as st

def require_role(roles):

    st.write("AUTH CHECK RUNNING")
    st.write("Session:", st.session_state)

    if not st.session_state.get("logged_in"):
        st.error("Please login first")
        st.stop()

    role = st.session_state.get("role")

    if role not in roles:
        st.error("Access Denied")
        st.stop()