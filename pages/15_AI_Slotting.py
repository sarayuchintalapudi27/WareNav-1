from utils.auth import require_role

require_role(["Manager"])

import streamlit as st

st.title(
    "🧠 AI Slotting"
)

st.info("""
Frequently picked products
should be moved closer
to the packing station.
""")

st.success("""
Recommendation:

Move Product 22
from Rack R45

to Rack R3

Expected Saving:
18% Walking Distance
""")

from utils.theme import apply_theme
apply_theme()