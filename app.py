
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="Restaurant Profitability Dashboard",
    page_icon="🍽️",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("data/restaurant_final.csv")

df = load_data()

# Dashboard title
st.title("🍽️ Restaurant Profitability Dashboard")

st.markdown("""
### Cost Structure and Channel-Wise Profitability Analysis

Explore restaurant revenue, profit margins, sales channels,
operating costs and business performance.
""")

st.divider()

# Dataset information
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Restaurants", f"{len(df):,}")

with col2:
    st.metric("Total Revenue", f"{df['TotalRevenue'].sum():,.2f}")

with col3:
    st.metric("Average Profit Margin", f"{df['ProfitMargin'].mean():.2f}%")

st.success("Restaurant dataset loaded successfully!")
