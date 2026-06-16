
import streamlit as st
import pandas as pd
import qrcode
from io import BytesIO

st.title("🔳 Product QR Generator")

df = pd.read_csv("products.csv")

product = st.selectbox(
    "Select Product",
    df["Product"]
)

if st.button("Generate QR"):

    row = df[df["Product"] == product].iloc[0]

    qr_data = f"""
    SKU:{row['SKU']}
    PRODUCT:{row['Product']}
    BIN:{row['Bin']}
    WAREHOUSE:{row['Warehouse']}
    """

    qr = qrcode.make(qr_data)

    buf = BytesIO()
    qr.save(buf)

    st.image(buf)

from utils.theme import apply_theme
apply_theme()