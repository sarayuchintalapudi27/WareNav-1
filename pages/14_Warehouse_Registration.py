from utils.auth import require_role

require_role(["Manager"])

import streamlit as st
import pandas as pd

st.title("🏭 Register Warehouse")

name = st.text_input(
    "Warehouse Name"
)

manager = st.text_input(
    "Manager Name"
)

if st.button("Register"):

    df = pd.read_csv(
        "warehouses.csv"
    )

    new = pd.DataFrame(
        [[name, manager]],
        columns=df.columns
    )

    df = pd.concat([df,new])

    df.to_csv(
        "warehouses.csv",
        index=False
    )

    st.success(
        "Warehouse Registered"
    )

from utils.theme import apply_theme
apply_theme()