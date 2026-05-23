import streamlit as st
import requests
from config import BASE_URL

st.title("📊 Dashboard")

# ── Fetch data ───────────────────────────────
products_res = requests.get(f"{BASE_URL}/products/")
sales_res = requests.get(f"{BASE_URL}/sales/")
invoices_res = requests.get(f"{BASE_URL}/invoices/")

products = products_res.json() if products_res.status_code == 200 else []
sales = sales_res.json() if sales_res.status_code == 200 else []
invoices = invoices_res.json() if invoices_res.status_code == 200 else []

# ── Top metrics ──────────────────────────────
st.subheader("Overview")
col1, col2, col3, col4 = st.columns(4)

total_revenue = sum(i["total_amount"] for i in invoices)
total_sales = len(sales)
total_products = len(products)
low_stock = [p for p in products if p["quantity"] < 10]

col1.metric("Total Revenue", f"₹{total_revenue:.2f}")
col2.metric("Total Sales", total_sales)
col3.metric("Total Products", total_products)
col4.metric("Low Stock Items", len(low_stock), delta=f"-{len(low_stock)}", delta_color="inverse")

st.markdown("---")

# ── Charts ───────────────────────────────────
if sales:
    import pandas as pd

    col1, col2 = st.columns(2)

    # Payment method breakdown
    with col1:
        st.subheader("Sales by Payment Method")
        payment_counts = {}
        for s in sales:
            method = s["payment_method"]
            payment_counts[method] = payment_counts.get(method, 0) + 1
        st.bar_chart(payment_counts)

    # Revenue per product
    with col2:
        st.subheader("Revenue by Product")
        product_map = {p["id"]: p["name"] for p in products}
        revenue_map = {}
        for s in sales:
            name = product_map.get(s["product_id"], f"Product {s['product_id']}")
            revenue_map[name] = revenue_map.get(name, 0) + s["total_price"]
        st.bar_chart(revenue_map)

    st.markdown("---")

    # Sales over time
    st.subheader("Sales Over Time")
    df = pd.DataFrame(sales)
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["date"] = df["created_at"].dt.date
    sales_by_date = df.groupby("date")["total_price"].sum()
    st.line_chart(sales_by_date)

else:
    st.info("No sales data yet. Complete some sales from the Billing page first!")

st.markdown("---")

# ── Low stock warning ────────────────────────
if low_stock:
    st.subheader("⚠️ Low Stock Alert")
    st.dataframe(
        low_stock,
        column_config={
            "id": "ID",
            "name": "Product",
            "category": "Category",
            "price": st.column_config.NumberColumn("Price (₹)", format="₹%.2f"),
            "quantity": "Stock Left"
        },
        use_container_width=True
    )