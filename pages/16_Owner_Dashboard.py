from utils.auth import require_role

require_role(["Owner"])

import streamlit as st

st.title("🏢 Owner Dashboard")

st.metric(
    "Warehouses",
    "3"
)

st.metric(
    "Managers",
    "12"
)

st.metric(
    "Employees",
    "154"
)

st.metric(
    "Monthly Revenue",
    "$12,500"
)

st.success(
    "All Warehouses Operational"
)