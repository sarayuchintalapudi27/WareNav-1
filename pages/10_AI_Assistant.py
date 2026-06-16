import streamlit as st
import pandas as pd

st.title("🤖 WareNav AI Assistant")

products = pd.read_csv("products.csv")

st.success(f"📦 Connected to {len(products)} warehouse products")

question = st.text_input(
    "Ask about a product, SKU, quantity, or location"
)

if question:

    question = question.lower()

    found = False

    for _, row in products.iterrows():

        product_name = str(row["Product"]).lower()

        if product_name in question:

            st.success("Product Found")

            st.write(f"**Product:** {row['Product']}")
            st.write(f"**SKU:** {row['SKU']}")
            st.write(f"**Quantity:** {row['Quantity']}")
            st.write(f"**Bin Location:** {row['Bin']}")
            st.write(f"**Warehouse:** {row['Warehouse']}")

            found = True
            break

    if not found:

        st.warning(
            "I couldn't find that product in the warehouse inventory."
        )