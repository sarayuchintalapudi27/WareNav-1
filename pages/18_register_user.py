import streamlit as st
import pandas as pd

st.title("📝 User Registration")

username = st.text_input("Username")

password = st.text_input(
    "Password",
    type="password"
)

role = st.selectbox(
    "Role",
    ["Employee","Manager"]
)

warehouse = st.text_input(
    "Warehouse"
)

if st.button("Register"):

    users = pd.read_csv("users.csv")

    if username in users["Username"].values:

        st.error(
            "Username already exists"
        )

    else:

        new_user = pd.DataFrame([{
            "Username": username,
            "Password": password,
            "Role": role,
            "Warehouse": warehouse
        }])

        users = pd.concat(
            [users,new_user],
            ignore_index=True
        )

        users.to_csv(
            "users.csv",
            index=False
        )

        st.success(
            "Registration Successful"
        )