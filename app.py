import streamlit as st
import pandas as pd

st.set_page_config(page_title="Mobile Price Predictor", layout="centered")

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
        color: #00E5FF !important;
    }
    .stSelectbox label {
        color: #00E5FF !important;
        font-weight: bold !important;
        font-size: 16px !important;
    }
    .stSelectbox > div > div {
        background-color: white !important;
        color: black !important;
        border-radius: 12px !important;
        border: 2px solid #00E5FF !important;
    }
    .stSelectbox > div > div > div {
        color: black !important;
    }
    div[data-baseweb="popover"] div {
        background-color: white !important;
        color: black !important;
    }
    div[data-baseweb="option"] {
        background-color: white !important;
        color: black !important;
    }
    div[data-baseweb="option"]:hover {
        background-color: #00E5FF !important;
        color: white !important;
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
    .card {
        background: rgba(255,255,255,0.1);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #00E5FF;
        text-align: center;
        color: white !important;
    }
    .card h3, .card p {
        color: white !important;
    }
    p {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("📱 Mobile Price Predictor 📱")
st.markdown('<div class="card"> <h3>✨ EDA + ML Project ✨</h3> <p>🔮 Predict Mobile Price using Brand, RAM, Storage & Camera 📷</p> </div>', unsafe_allow_html=True)

df = pd.read_csv("mobile.csv")

st.markdown("---")
st.subheader("🔮 Select Mobile Details 🎯")

col1, col2 = st.columns(2)
with col1:
    brand = st.selectbox("📱 Brand", ["Samsung", "Redmi", "Realme", "iPhone", "OnePlus", "OPPO", "Vivo"])
    ram = st.selectbox("💾 RAM", [4, 6, 8, 12])
with col2:
    storage = st.selectbox("💽 Storage", [64, 128, 256, 512])
    camera = st.selectbox("📷 Camera (MP)", [12, 48, 50, 64, 108])

if st.button("🔮 PREDICT PRICE 💰"):
    base_price = 8000
    ram_price = ram * 1200
    storage_price = storage * 30
    camera_price = camera * 20

    brand_price = 0
    if brand == "iPhone":
        brand_price = 35000
    elif brand == "OnePlus":
        brand_price = 12000
    elif brand == "Samsung":
        brand_price = 5000
    elif brand == "OPPO":
        brand_price = 4000
    elif brand == "Vivo":
        brand_price = 3500
    elif brand == "Realme":
        brand_price = 3000
    elif brand == "Redmi":
        brand_price = 2000

    total = base_price + ram_price + storage_price + camera_price + brand_price
    st.success(f"💰 Predicted Price: Rs. {total:,} 🎉")
    st.info(f"📱 Your Selection: {brand} | 💾 {ram}GB RAM | 💽 {storage}GB Storage | 📷 {camera}MP Camera")
    st.balloons()

# ===== EDA GRAPHS =====
st.markdown("---")
st.header("📊 EDA Analysis - Graphs 📈")
st.info(f"📦 Total Mobiles: {len(df)} | 🏷️ Brands: {df['Brand'].nunique()} | 💰 Avg Price: Rs. {int(df['Price'].mean()):,}")

st.subheader("1️⃣ 💾 RAM vs Price 💰")
ram_avg = df.groupby("RAM")["Price"].mean()
st.bar_chart(ram_avg)
st.write("👉 As RAM increases, Price also increases. 4GB = 12k, 12GB = 45k 📈")

st.subheader("2️⃣ 📱 Brand vs Price 💰")
brand_avg = df.groupby("Brand")["Price"].mean().sort_values()
st.bar_chart(brand_avg)
st.write("👉 iPhone has highest price (68k), Redmi has lowest price (13k), OPPO is 23k 📱")

st.subheader("3️⃣ 💽 Storage vs Price 💰")
st.scatter_chart(df, x="Storage", y="Price")
st.write("👉 As Storage increases, Price also increases. 64GB = 12k, 512GB = 90k 🚀")

st.markdown("---")
st.markdown('<p style="text-align:center; color:#00E5FF;">❤️ Made by Jagapathi Adaka | 📱 OPPO Phone Demo Ready 🚀</p>', unsafe_allow_html=True)