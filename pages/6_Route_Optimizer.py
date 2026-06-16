import streamlit as st
import pandas as pd

st.title("🗺 Smart Route Optimizer")

products = pd.read_csv("products.csv")

selected = st.multiselect(
    "Select Products",
    products["Product"]
)

if st.button("Generate Route"):

    route = []

    for product in selected:

        row = products[
            products["Product"] == product
        ].iloc[0]

        route.append(
            (product,row["Bin"])
        )

    route = sorted(route,key=lambda x:x[1])

    st.success("Optimized Route Generated")

    st.markdown("### 🚶 Route")

    st.write("ENTRY GATE")

    total_steps = 0

    for i,item in enumerate(route):

        st.write(
            f"{i+1}. {item[0]} → 📍 {item[1]}"
        )

        total_steps += 1

    st.write("📦 PACKING STATION")
    st.write("🚚 EXIT GATE")

    st.metric(
        "Estimated Stops",
        total_steps
    )

    st.metric(
        "Estimated Time",
        f"{total_steps*2} mins"
    )