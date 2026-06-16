import streamlit as st

def apply_theme():
    st.markdown("""
    <style>

    .stApp {
        background-color: #0B1220;
    }

    h1,h2,h3,h4,h5,h6,p,label {
        color: white !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #111827;
    }

    section[data-testid="stSidebar"] * {
        color: white !important;
    }

    </style>
    """, unsafe_allow_html=True)