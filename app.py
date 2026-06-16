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

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.markdown("""
    <div style="
    background:#1E293B;
    padding:20px;
    border-radius:15px;
    text-align:center;">
    <h4 style="color:white;">Inventory Accuracy</h4>
    <h2 style="color:#06B6D4;">95%</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="
    background:#1E293B;
    padding:20px;
    border-radius:15px;
    text-align:center;">
    <h4 style="color:white;">Search Time</h4>
    <h2 style="color:#06B6D4;">-70%</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="
    background:#1E293B;
    padding:20px;
    border-radius:15px;
    text-align:center;">
    <h4 style="color:white;">Errors</h4>
    <h2 style="color:#06B6D4;">-50%</h2>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="
    background:#1E293B;
    padding:20px;
    border-radius:15px;
    text-align:center;">
    <h4 style="color:white;">Productivity</h4>
    <h2 style="color:#06B6D4;">+30%</h2>
    </div>
    """, unsafe_allow_html=True)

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