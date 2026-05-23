import streamlit as st
import requests
from config import BASE_URL

st.title("💰 Billing")

# ── Fetch products for dropdown ──────────────
response = requests.get(f"{BASE_URL}/products/")
products = response.json() if response.status_code == 200 else []

if not products:
    st.warning("No products available. Please add products first.")
    st.stop()

# ── Create sale form ─────────────────────────
st.subheader("New Sale")

product_options = {p["name"]: p for p in products}

with st.form("billing_form"):
    col1, col2 = st.columns(2)

    with col1:
        selected_name = st.selectbox("Select Product", list(product_options.keys()))
        quantity = st.number_input("Quantity", min_value=1, step=1)

    with col2:
        payment_method = st.selectbox("Payment Method", ["cash", "digital", "credit"])

        # Show selected product details
        selected = product_options[selected_name]
        st.metric("Price per unit", f"₹{selected['price']}")
        st.metric("Stock available", selected["quantity"])

    submitted = st.form_submit_button("Complete Sale", type="primary")

    if submitted:
        if quantity > selected["quantity"]:
            st.error(f"Not enough stock! Only {selected['quantity']} units available.")
        else:
            # Create sale
            sale_response = requests.post(f"{BASE_URL}/sales/", json={
                "product_id": selected["id"],
                "quantity_sold": quantity,
                "payment_method": payment_method
            })

            if sale_response.status_code == 200:
                sale = sale_response.json()

                # Auto generate invoice
                inv_response = requests.post(f"{BASE_URL}/invoices/{sale['id']}")
                invoice = inv_response.json() if inv_response.status_code == 200 else None

                st.success("✅ Sale completed successfully!")

                # Show receipt
                st.markdown("---")
                st.subheader("🧾 Receipt")
                col1, col2, col3 = st.columns(3)
                col1.metric("Product", selected_name)
                col2.metric("Quantity", quantity)
                col3.metric("Total", f"₹{sale['total_price']}")

                if invoice:
                    st.info(f"Invoice Number: **{invoice['invoice_number']}**")
            else:
                st.error("Sale failed. Try again.")

# ── Recent Sales ─────────────────────────────
st.markdown("---")
st.subheader("Recent Sales")

sales_response = requests.get(f"{BASE_URL}/sales/")
if sales_response.status_code == 200:
    sales = sales_response.json()
    if sales:
        st.dataframe(
            sales,
            column_config={
                "id": "Sale ID",
                "product_id": "Product ID",
                "quantity_sold": "Qty Sold",
                "total_price": st.column_config.NumberColumn("Total (₹)", format="₹%.2f"),
                "payment_method": "Payment",
                "created_at": "Date & Time"
            },
            use_container_width=True
        )
    else:
        st.warning("No sales yet.")