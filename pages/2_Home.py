import streamlit as st

st.title("📦 WareNav Dashboard")

role = st.session_state.get("role", "Employee")

if role == "Employee":

    st.subheader("👷 Employee Tools")

    col1,col2 = st.columns(2)

    with col1:
        if st.button("📷 Scan QR"):
            st.switch_page("pages/4_QR_Scanner.py")

        if st.button("🔍 Product Search"):
            st.switch_page("pages/3_Product_Search.py")

    with col2:
        if st.button("🗺 Route Navigation"):
            st.switch_page("pages/6_Route_Optimizer.py")

        if st.button("📍 Product Tracking"):
            st.switch_page("pages/13_Product_Tracking.py")

elif role == "Manager":

    st.subheader("👨‍💼 Manager Tools")

    if st.button("📦 Inventory"):
        st.switch_page("pages/5_Inventory.py")

    if st.button("📊 Analytics"):
        st.switch_page("pages/9_Analytics.py")

    if st.button("🏭 Warehouse Map"):
        st.switch_page("pages/12_Warehouse_Map.py")

elif role == "Owner":

    st.subheader("🏢 Owner Tools")

    if st.button("💰 Owner Dashboard"):
        st.switch_page("pages/16_Owner_Dashboard.py")

role = st.session_state.get("role")
if role == "Host":

    st.subheader(
        "🏢 Host Portal"
    )

    st.page_link(
        "pages/16_Host_Dashboard.py",
        label="Host Dashboard"
    )

    st.page_link(
        "pages/18_User_Management.py",
        label="User Management"
    )

st.divider()

if st.button("🚪 Logout"):

    st.session_state.clear()

    st.switch_page(
        "pages/1_Login.py"
    )