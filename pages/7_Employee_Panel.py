from utils.auth import require_role

require_role(["Employee"])

import streamlit as st

st.title("👷 Employee Dashboard")

st.metric(
    "Tasks Completed Today",
    "14"
)

st.metric(
    "Accuracy",
    "98%"
)

st.metric(
    "Products Picked",
    "256"
)

st.divider()

st.subheader("Today's Tasks")

tasks = [
    "Pick Laptop from A1",
    "Pick Mouse from A3",
    "Pick Monitor from B1",
    "Verify QR Code at Rack C2"
]

for task in tasks:
    st.checkbox(task)

st.divider()

note = st.text_area(
    "Shift Handover Notes"
)

if st.button("Submit Notes"):
    st.success("Notes Saved")
    
from utils.theme import apply_theme
apply_theme()