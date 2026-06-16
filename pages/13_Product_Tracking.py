from utils.auth import require_role

require_role(["Employee"])

import streamlit as st
import pandas as pd

st.title("📍 Product Tracking")

df = pd.read_csv("products.csv")

sku = st.text_input(
    "Enter SKU"
)

if sku:

    result = df[
        df["SKU"] == sku
    ]

    if len(result):

        row = result.iloc[0]

        st.success(
            "Product Located"
        )

        st.write(
            f"Warehouse: {row['Warehouse']}"
        )

        st.write(
            f"Bin: {row['Bin']}"
        )

        st.write(
            f"Quantity: {row['Quantity']}"
        )

from utils.theme import apply_theme
apply_theme()