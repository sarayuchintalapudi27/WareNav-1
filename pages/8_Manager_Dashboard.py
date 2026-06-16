from utils.auth import require_role

require_role(["Manager"])


import streamlit as st
import pandas as pd

st.title("📊 Manager Dashboard")

df = pd.read_csv("products.csv")

total_products = len(df)

total_stock = df["Quantity"].sum()

low_stock = len(
    df[df["Quantity"] < 20]
)

c1,c2,c3 = st.columns(3)

c1.metric(
    "Products",
    total_products
)

c2.metric(
    "Stock Units",
    total_stock
)

c3.metric(
    "Low Stock",
    low_stock
)

st.divider()

st.dataframe(
    df,
    use_container_width=True
)
low = df[df["Quantity"] < 30]

if len(low):

    st.error(
        f"{len(low)} products need restocking"
    )

    st.dataframe(low)

from utils.theme import apply_theme
apply_theme()