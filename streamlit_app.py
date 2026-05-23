import streamlit as st

st.set_page_config(
    page_title = "StockSync",
    page_icon="🛒",
    layout = "wide"
)
st.title("🛒 StockSync")
st.markdown("Welcome to StockSync - your retail management system")
st.markdown("-----")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("📦 Products\nManage your inventory")

with col2:
    st.info("💰 Billing\nProcess sales")

with col3:
    st.info("🧾 Invoices\nView all invoices")