import streamlit as st

st.set_page_config(
    page_title="Warehouse Map",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 Dakshin Automotive Parts Warehouse")

st.markdown("""
### 📍 Interactive Warehouse Layout
Navigate products efficiently from Entry Gate to Packing Station
""")

st.markdown("""
<style>
.rack{
    background:#1E293B;
    padding:15px;
    border-radius:12px;
    text-align:center;
    color:white;
    margin-bottom:10px;
    border:2px solid #2563EB;
}
.walkway{
    background:#FACC15;
    padding:10px;
    border-radius:10px;
    text-align:center;
    font-weight:bold;
    color:black;
}
.entry{
    background:#22C55E;
    padding:15px;
    border-radius:10px;
    text-align:center;
    color:white;
    font-weight:bold;
}
.exit{
    background:#EF4444;
    padding:15px;
    border-radius:10px;
    text-align:center;
    color:white;
    font-weight:bold;
}
.pack{
    background:#06B6D4;
    padding:15px;
    border-radius:10px;
    text-align:center;
    color:white;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="entry">
🚚 ENTRY GATE
</div>
""", unsafe_allow_html=True)

st.write("")

# Top Section
c1,c2,c3 = st.columns(3)

with c1:
    st.markdown('<div class="rack">A Rack<br>A1-A30</div>', unsafe_allow_html=True)
    st.markdown('<div class="rack">D Rack<br>D1-D10</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="rack">B Rack<br>B1-B20</div>', unsafe_allow_html=True)
    st.markdown('<div class="rack">E Rack<br>E1-E20</div>', unsafe_allow_html=True)

with c3:
    st.markdown('<div class="rack">C Rack<br>C1-C10</div>', unsafe_allow_html=True)
    st.markdown('<div class="rack">F Rack<br>F1-F20</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="walkway">🚶 MAIN WALKWAY</div>',
    unsafe_allow_html=True
)

st.write("")

# Middle Section
c1,c2,c3 = st.columns(3)

with c1:
    st.markdown('<div class="rack">G Rack<br>G1-G18</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="rack">H Rack<br>H1-H25</div>', unsafe_allow_html=True)

with c3:
    st.markdown('<div class="rack">I Rack<br>I1-I20</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="walkway">🚶 MAIN WALKWAY</div>',
    unsafe_allow_html=True
)

st.write("")

# Bottom Section
c1,c2 = st.columns(2)

with c1:
    st.markdown('<div class="rack">J Rack<br>J1-J30</div>', unsafe_allow_html=True)
    st.markdown('<div class="rack">L Rack<br>L1-L30</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="rack">K Rack<br>K1-K30</div>', unsafe_allow_html=True)
    st.markdown('<div class="rack">M Rack<br>M1-M30</div>', unsafe_allow_html=True)

st.write("")

st.markdown("""
<div class="pack">
📦 PACKING STATION
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
<div class="exit">
🚚 EXIT GATE
</div>
""", unsafe_allow_html=True)

st.divider()

st.subheader("🔍 Find Rack")

rack = st.selectbox(
    "Select Rack",
    [
        "A","B","C","D","E","F",
        "G","H","I","J","K","L","M"
    ]
)

st.success(
    f"Navigate to Rack {rack} using the nearest walkway."
)

if st.button("🗺 Open Route Optimizer"):
    st.switch_page("pages/6_Route_Optimizer.py")