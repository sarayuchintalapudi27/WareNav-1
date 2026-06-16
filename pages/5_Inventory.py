from utils.auth import require_role

require_role(["Manager"])


import streamlit as st
import pandas as pd

st.title("📦 Inventory Management")

df = pd.read_csv("products.csv")

st.dataframe(df, use_container_width=True)

st.divider()

st.subheader("➕ Add New Product")

sku = st.text_input("SKU")
product = st.text_input("Product Name")
bin_loc = st.text_input("Bin Location")
qty = st.number_input("Quantity", 0, 10000)
warehouse = st.selectbox(
    "Warehouse",
    [
        "Hyderabad Warehouse",
        "Mumbai Warehouse",
        "Delhi Warehouse"
    ]
)

st.subheader("➕ Add New Product")

sku = st.text_input("SKU")

product = st.text_input("Product Name")

category = st.text_input("Category")

qty = st.number_input(
    "Quantity",
    min_value=0
)

bin_loc = st.text_input("Bin Location")

warehouse = st.text_input(
    "Warehouse Name"
)

if st.button("Add Product"):

    new_row = pd.DataFrame([{
        "SKU": sku,
        "Product": product,
        "Category": category,
        "Quantity": qty,
        "Bin": bin_loc,
        "Warehouse": warehouse
    }])

    df = pd.concat(
        [df,new_row],
        ignore_index=True
    )

    df.to_csv(
        "products.csv",
        index=False
    )

    st.success(
        "✅ Product Added Successfully"
    )

    st.rerun()