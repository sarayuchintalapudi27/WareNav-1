

from utils.auth import require_role

require_role(["Employee"])

import streamlit as st
import pandas as pd

df = pd.read_csv(
    "products.csv"
)

st.title(
    "🔍 Product Search"
)

product = st.text_input(
    "Search Product"
)

if product:

    result = df[
        df["Product"].str.contains(
            product,
            case=False
        )
    ]

    if len(result):

        st.success(
            "Product Found"
        )

        st.dataframe(
            result,
            use_container_width=True
        )

    else:

        st.error(
            "Product Not Found"
        )
from utils.theme import apply_theme
apply_theme()