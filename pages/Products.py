import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title("📦 Products")

# ── Add New Product ──────────────────────────
st.subheader("Add New Product")

with st.form("add_product_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Product Name")
        category = st.text_input("Category")
    with col2:
        price = st.number_input("Price (₹)", min_value=0.0, step=0.5)
        quantity = st.number_input("Quantity", min_value=0, step=1)

    submitted = st.form_submit_button("Add Product")

    if submitted:
        if not name:
            st.error("Product name is required!")
        else:
            response = requests.post(f"{BASE_URL}/products/", json={
                "name": name,
                "category": category,
                "price": price,
                "quantity": quantity
            })
            if response.status_code == 200:
                st.success(f"✅ '{name}' added successfully!")
            else:
                st.error("Something went wrong. Try again.")

# ── View All Products ────────────────────────
st.markdown("---")
st.subheader("All Products")

response = requests.get(f"{BASE_URL}/products/")

if response.status_code == 200:
    products = response.json()
    if products:
        st.dataframe(
            products,
            column_config={
                "id": "ID",
                "name": "Product Name",
                "category": "Category",
                "price": st.column_config.NumberColumn("Price (₹)", format="₹%.2f"),
                "quantity": "Stock"
            },
            use_container_width=True
        )
    else:
        st.warning("No products found. Add one above!")
else:
    st.error("Could not connect to the backend. Is the server running?")