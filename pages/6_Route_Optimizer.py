from utils.auth import require_role

require_role(["Employee"])

import streamlit as st

st.title("🗺 Route Optimizer")

products = st.multiselect(
    "Select Products To Pick",
    [
        "Laptop",
        "Keyboard",
        "Mouse",
        "Monitor",
        "Headphones"
    ]
)

if st.button("Generate Route"):

    st.success("Optimized Route Generated")

    st.markdown("""
    ### Picking Route

    🚶 Start Entrance

    ➜ A1 (Laptop)

    ➜ A2 (Keyboard)

    ➜ A3 (Mouse)

    ➜ B1 (Monitor)

    ➜ Packing Station

    """)
from utils.theme import apply_theme
apply_theme()