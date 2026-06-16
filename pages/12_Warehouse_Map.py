from utils.auth import require_role

require_role(["Manager"])

import streamlit as st

st.title("🗺 Warehouse Layout")

cols = st.columns(5)

for i in range(1,26):

    cols[(i-1)%5].button(
        f"A{i}"
    )

from utils.theme import apply_theme
apply_theme()