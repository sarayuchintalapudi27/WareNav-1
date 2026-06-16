from utils.auth import require_role

require_role(["Employee"])

import streamlit as st

st.title("📷 QR Scanner")

st.info("""
For the demo:
1. Open this page on your phone
2. Allow camera permission
3. Take a picture of the QR code
4. Upload the image
""")

img = st.camera_input("Scan QR Code")

if img:

    st.success("QR Image Captured")

    st.image(img)
from utils.theme import apply_theme
apply_theme()  