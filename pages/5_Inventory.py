from utils.auth import require_role

require_role(["Manager"])


import streamlit as st
import pandas as pd

st.title("📦 Inventory Management")

df = pd.read_csv("products.csv")

st.dataframe(df, use_container_width=True)

st.divider()


st.subheader("➕ Add New Product")

with st.form("add_product_form"):

    sku = st.text_input(
        "SKU",
        key="new_sku"
    )

    product = st.text_input(
        "Product Name",
        key="new_product"
    )

    category = st.text_input(
        "Category",
        key="new_category"
    )

    quantity = st.number_input(
        "Quantity",
        min_value=0,
        key="new_qty"
    )

    bin_loc = st.text_input(
        "Bin",
        key="new_bin"
    )

    warehouse = st.text_input(
        "Warehouse",
        value="Dakshin Automotive Parts Warehouse",
        key="new_warehouse"
    )

    submitted = st.form_submit_button(
        "Add Product"
    )

if submitted:

    new_row = pd.DataFrame([{
        "SKU": sku,
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Bin": bin_loc,
        "Warehouse": warehouse
    }])

    df = pd.concat(
        [df, new_row],
        ignore_index=True
    )

    df.to_csv(
        "products.csv",
        index=False
    )

    st.success("✅ Product Added Successfully")
    st.rerun()