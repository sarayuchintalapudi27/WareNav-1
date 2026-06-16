from utils.auth import require_role

require_role(["Manager"])

import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Analytics")

df = pd.read_csv("products.csv")

fig = px.bar(
    df,
    x="Product",
    y="Quantity",
    color="Warehouse"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

fig2 = px.pie(
    df,
    names="Warehouse",
    values="Quantity"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

from utils.theme import apply_theme
apply_theme()