import streamlit as st
import pandas as pd

st.set_page_config(page_title="Mobile Price Predictor", layout="centered")

# simple css for background and button
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0F2027, #203A43, #2C5364);
}
h1 { color: #00E5FF !important; text-align: center; }
h2, h3 { color: white !important; }
.stSelectbox label { color: white !important; font-weight: bold; }
.stButton > button {
    background: linear-gradient(90deg, #FF512F, #F09819) !important;
    color: white !important;
    font-size: 20px !important;
    font-weight: bold !important;
    border-radius: 15px !important;
    width: 100% !important;
}
</style>
""", unsafe_allow_html=True)

st.title("📱 Mobile Price Predictor")
st.write("Select features and get price")

# loading data
try:
    df = pd.read_csv("mobile_prices.csv")
except:
    # if file not found, using sample data
    df = pd.DataFrame({
        'Brand': ['Samsung','Samsung','OPPO','Vivo','Realme','Xiaomi','Apple','OnePlus']*20,
        'RAM': [4,6,8,4,6,8,12,8]*20,
        'Storage': [64,128,128,64,128,128,256,256]*20,
        'Camera': [12,48,50,13,64,108,12,50]*20,
        'Battery': [4000,5000,5000,4000,5000,5000,4000,5000]*20,
        'Price': [15000,22000,19960,14000,18000,20000,65000,35000]*20
    })

# taking inputs from user
col1, col2 = st.columns(2)

with col1:
    brand = st.selectbox("Select Brand", sorted(df['Brand'].unique()))
    ram = st.selectbox("RAM (GB)", [2,4,6,8,12,16])
    camera = st.selectbox("Camera (MP)", [8,12,13,48,50,64,108,200])

with col2:
    storage = st.selectbox("Storage (GB)", [32,64,128,256,512])
    battery = st.selectbox("Battery (mAh)", [3000,4000,4500,5000,6000])
    screen = st.selectbox("Screen Size", [5.0,5.5,6.0,6.1,6.5,6.7,6.8,7.0])

if st.button("🔮 PREDICT PRICE"):

    # base price based on brand
    if brand == "Apple":
        base = 45000
    elif brand == "Samsung":
        base = 15000
    elif brand == "OnePlus":
        base = 25000
    elif brand == "OPPO":
        base = 14000
    elif brand == "Vivo":
        base = 13000
    elif brand == "Realme":
        base = 12000
    else:
        base = 12000

    # calculating price
    price = base + ram*1200 + storage*40 + camera*80 + battery//1000*1000
    price = price + int(screen*1000)

    # showing result in yellow box
    st.markdown(f"""
    <div style="background-color:#FFD700; padding:25px; border-radius:20px; text-align:center;">
        <p style="color:black;">{brand} | {ram}GB RAM | {storage}GB | {camera}MP | {battery}mAh | {screen} inch</p>
        <h1 style="color:black;">Predicted Price: Rs. {price:,}</h1>
        <p style="color:black;">Best Price For This Configuration</p>
    </div>
    """, unsafe_allow_html=True)
    st.balloons()

st.markdown("---")
st.subheader("📊 Price Analysis - 3 Graphs")

st.write("### 1. Brand Wise Average Price")
st.bar_chart(df.groupby('Brand')['Price'].mean())

st.write("### 2. RAM vs Price")
st.line_chart(df.groupby('RAM')['Price'].mean())

st.write("### 3. Storage vs Price")
st.bar_chart(df.groupby('Storage')['Price'].mean())

st.success("✅ 3 Graphs Completed - EDA Done!")
