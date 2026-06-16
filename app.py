from utils.theme import apply_theme
import streamlit as st

st.set_page_config(
    page_title="WareNav",
    page_icon="📦",
    layout="wide"
)

apply_theme()

st.markdown("""
<div style="
padding:50px;
border-radius:25px;
background:linear-gradient(
135deg,
#0F172A,
#2563EB
);
">
<h1 style="color:white;">
📦 WareNav
</h1>

<h2 style="color:white;">
The Shortest Path To Every Product
</h2>

<p style="color:white;font-size:20px;">
Smart Warehouse Navigation &
Inventory Management System
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
### 🏭 Welcome to WareNav

WareNav is a smart warehouse navigation system designed to help employees:

- 🔍 Find products instantly
- 📷 Scan QR codes for verification
- 🗺 Navigate through warehouse racks
- 📦 Track inventory movement
- 🤖 Receive AI-powered storage suggestions
- 📊 Help managers monitor operations

Use the menu on the left to access modules.
""")

st.markdown("### 🚀 Core Features")

features = [
    "QR Product Tracking",
    "Smart Route Optimization",
    "Warehouse Mapping",
    "Employee Dashboard",
    "Manager Dashboard",
    "Inventory Analytics",
    "AI Assistant"
]

for feature in features:
    st.success(feature)