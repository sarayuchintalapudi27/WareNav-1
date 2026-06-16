from utils.auth import require_role
require_role(["Employee"])

from utils.theme import apply_theme
apply_theme()

import streamlit as st

st.title("👷 Employee Dashboard")

employee_name = st.session_state.get(
    "username",
    "Employee"
)

st.success(
    f"Welcome, {employee_name}"
)

c1,c2,c3 = st.columns(3)

c1.metric("Assigned Orders", 8)
c2.metric("Completed", 5)
c3.metric("Pending", 3)

st.divider()

st.subheader("⚡ Quick Actions")

col1,col2 = st.columns(2)

with col1:
    if st.button("📷 Scan QR Code"):
        st.switch_page("pages/4_QR_Scanner.py")

    if st.button("🔍 Product Search"):
        st.switch_page("pages/3_Product_Search.py")

with col2:
    if st.button("🗺 Route Optimizer"):
        st.switch_page("pages/6_Route_Optimizer.py")

    if st.button("📍 Product Tracking"):
        st.switch_page("pages/13_Product_Tracking.py")

st.divider()

st.subheader("📝 Shift Notes")

note = st.text_area(
    "Leave notes for next shift"
)

if st.button("Save Note"):
    st.success("Shift note saved")