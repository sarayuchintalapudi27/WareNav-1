import streamlit as st
import pandas as pd


st.title("🏢 Host Dashboard")

users = pd.read_csv("users.csv")

st.subheader("Registered Users")

st.dataframe(users)

st.subheader("System Statistics")

st.metric(
    "Total Users",
    len(users)
)

st.metric(
    "Managers",
    len(users[
        users["Role"]=="Manager"
    ])
)

st.metric(
    "Employees",
    len(users[
        users["Role"]=="Employee"
    ])
)