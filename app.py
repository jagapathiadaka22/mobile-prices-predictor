import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Mobile Price Predictor", layout="centered")

# --- CSS - ALL DROP BOX FIX ---
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0F2027 0%, #203A43 50%, #2C5364 100%);
}
h1 {
    color: #00E5FF !important;
    text-align: center;
    font-size: 42px !important;
}
h2, h3 {
    color: white !important;
}
.stSelectbox label {
    color: white !important;
    font-weight: bold;
}
.stButton > button {
    background: linear-gradient(90deg, #FF512F, #F09819) !important;
    color: white !important;
    font-size: 20px !important;
    font-weight: bold !important;
    border-radius: 15px !important;
    padding: 12px 30px !important;
    border: none !important;
    width: 100% !important;
}
/* ALL DROP BOX OPTIONS - BLACK FIX - Brand, RAM, Camera, Storage, Battery, Screen */
div[data-baseweb="popover"] div,
div[data-baseweb="menu"] div,
div[data-baseweb="option"],
ul li {
    color: black !important;
    background-color: white !important;
}
div[data-baseweb="select"] div {
    color: black !important;
}
</style>
""", unsafe_allow_html=True)

st.title("📱 Mobile Price Predictor")
st.markdown("<p style='text-align:center; font-size:18px; color:white;'>Select features & get price instantly!</p>", unsafe_allow_html=True)

# --- DATA LOAD ---
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("mobile_prices.csv")
        return df
    except:
        data = {
            'Brand': ['Samsung','Samsung','OPPO','Vivo','Realme','Xiaomi','Apple','OnePlus']*20,
            'RAM': [4,6,8,4,6,8,12,8]*20,
            'Storage': [64,128,128,64,128,128,256,256]*20,
            'Camera': [12,48,50,13,64,108,12,50]*20,
            'Battery': [4000,5000,5000,4000,5000,5000,4000,5000]*20,
            'Price': [15000,22000,19960,14000,18000,20000,65000,35000]*20
        }
        return pd.DataFrame(data)

df = load_data()

# --- INPUTS - ANNI DROP BOX ---
col1, col2 = st.columns(2)
with col1:
    brand = st.selectbox("Select Brand", sorted(df['Brand'].unique().tolist()))
    ram = st.selectbox("RAM (GB)", [2, 4, 6, 8, 12, 16])
    camera = st.selectbox("Camera (MP)", [8, 12, 13, 48, 50, 64, 108, 200])
with col2:
    storage = st.selectbox("Storage (GB)", [32, 64, 128, 256, 512])
    battery = st.selectbox("Battery (mAh)", [3000, 4000, 4500, 5000, 6000])
    screen = st.selectbox("Screen Size (inch)", [5.0, 5.5, 6.0, 6.1, 6.5, 6.7, 6.8, 7.0])

# --- PREDICT BUTTON ---
if st.button("🔮 PREDICT PRICE"):
    brand_price = {'Apple': 45000, 'Samsung': 15000, 'OnePlus': 25000, 'OPPO': 14000, 'Vivo': 13000, 'Realme': 12000, 'Xiaomi': 12000}
    base = brand_price.get(brand, 15000)
    price = base + (ram * 1200) + (storage * 40) + (camera * 80) + (battery // 1000 * 1000)
    price = int(price)

    st.markdown(f"""
    <div style="background-color:#FFD700; padding:25px; border-radius:20px; text-align:center; margin-top:20px;">
        <p style="color:black !important; font-size:18px; margin:0;">📱 Your Selection: {brand} | {ram}GB RAM | {storage}GB Storage | {camera}MP Camera | {battery}mAh Battery | {screen} inch</p>
        <h1 style="color:black !important; font-size:42px !important; margin:10px 0 0 0;">💰 Predicted Price: Rs. {price:,}</h1>
        <p style="color:black !important; font-size:16px; margin:10px 0 0 0;">✅ Best Price For This Configuration</p>
    </div>
    """, unsafe_allow_html=True)
    st.balloons()

# --- EDA SECTION - 3 GRAPHS ---
st.markdown("---")
st.subheader("📊 Price Analysis - 3 Graphs")

# Graph 1 - Brand Wise Average Price
st.write("### 1. Brand Wise Average Price")
st.bar_chart(df.groupby('Brand')['Price'].mean())

# Graph 2 - RAM vs Price
st.write("### 2. RAM vs Price")
st.line_chart(df.groupby('RAM')['Price'].mean())

# Graph 3 - Storage vs Price
st.write("### 3. Storage vs Price")
st.bar_chart(df.groupby('Storage')['Price'].mean())

st.success("✅ 3 Graphs Completed - EDA Done!")
