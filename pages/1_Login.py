import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="WareNav Login",
    page_icon="📦"
)

st.title("📦 WareNav")

st.subheader(
    "The Shortest Path To Every Product"
)

username = st.text_input("Username")

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    users = pd.read_csv("users.csv")

    user = users[
        (users["Username"] == username)
        &
        (users["Password"] == password)
    ]

    if len(user):

        row = user.iloc[0]

        st.session_state["logged_in"] = True
        st.session_state["username"] = row["Username"]
        st.session_state["role"] = row["Role"]
        st.session_state["warehouse"] = row["Warehouse"]

        st.success("Login Successful")

        st.switch_page("pages/2_Home.py")

    else:

        st.error(
            "Invalid Username or Password"
        )

st.info(
    "Need access? Contact your warehouse manager."
)