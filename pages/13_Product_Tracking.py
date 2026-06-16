from utils.auth import require_role
require_role(["Employee"])

from utils.theme import apply_theme
apply_theme()

import streamlit as st
import pandas as pd

st.title("📍 Product Tracking")

df = pd.read_csv("products.csv")

sku = st.text_input(
    "Enter SKU"
)

if sku:

    result = df[
        df["SKU"].str.upper()
        ==
        sku.upper()
    ]

    if len(result):

        row = result.iloc[0]

        st.success("✅ Product Located")

        st.write(
            f"**Product:** {row['Product']}"
        )

        st.write(
            f"**Category:** {row['Category']}"
        )

        st.write(
            f"**Warehouse:** {row['Warehouse']}"
        )

        st.write(
            f"**Bin Location:** {row['Bin']}"
        )

        st.write(
            f"**Current Quantity:** {row['Quantity']}"
        )

        if row["Quantity"] < 20:

            st.warning(
                "⚠ Low Stock"
            )

    else:

        st.error(
            "SKU not found"
        )