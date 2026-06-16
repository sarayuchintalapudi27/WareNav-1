import streamlit as st
import pandas as pd

st.title("📦 Pick & Pack Order")

df = pd.read_csv("products.csv")

sku = st.text_input(
    "SKU"
)

qty = st.number_input(
    "Quantity Picked",
    min_value=1
)

if st.button("Pack Product"):

    product = df[
        df["SKU"].str.upper()
        ==
        sku.upper()
    ]

    if len(product):

        idx = product.index[0]

        current_qty = df.loc[
            idx,
            "Quantity"
        ]

        if current_qty >= qty:

            df.loc[
                idx,
                "Quantity"
            ] -= qty

            df.to_csv(
                "products.csv",
                index=False
            )

            st.success(
                f"{qty} units packed"
            )

            st.write(
                f"Remaining Stock: {df.loc[idx,'Quantity']}"
            )

        else:

            st.error(
                "Not enough stock"
            )

    else:

        st.error(
            "SKU not found"
        )