import streamlit as st
import requests
from config import BASE_URL

st.title("🧾 Invoices")

# ── Fetch all invoices ───────────────────────
response = requests.get(f"{BASE_URL}/invoices/")

if response.status_code == 200:
    invoices = response.json()

    if invoices:
        st.subheader(f"Total Invoices: {len(invoices)}")

        # Summary metrics
        total_revenue = sum(i["total_amount"] for i in invoices)
        cash_count = sum(1 for i in invoices if i["payment_method"] == "cash")
        digital_count = sum(1 for i in invoices if i["payment_method"] == "digital")
        credit_count = sum(1 for i in invoices if i["payment_method"] == "credit")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Revenue", f"₹{total_revenue:.2f}")
        col2.metric("Cash Sales", cash_count)
        col3.metric("Digital Sales", digital_count)
        col4.metric("Credit Sales", credit_count)

        st.markdown("---")

        # Invoice table
        st.dataframe(
            invoices,
            column_config={
                "id": "ID",
                "invoice_number": "Invoice No.",
                "sale_id": "Sale ID",
                "total_amount": st.column_config.NumberColumn(
                    "Amount (₹)", format="₹%.2f"
                ),
                "payment_method": "Payment",
                "created_at": "Date & Time"
            },
            use_container_width=True
        )

        # Individual invoice viewer
        st.markdown("---")
        st.subheader("View Individual Invoice")
        invoice_ids = [i["invoice_number"] for i in invoices]
        selected_inv = st.selectbox("Select Invoice", invoice_ids)

        if selected_inv:
            inv = next(i for i in invoices if i["invoice_number"] == selected_inv)
            st.markdown(f"""
            ---
            ### 🧾 Invoice Details
            | Field | Value |
            |-------|-------|
            | Invoice Number | `{inv['invoice_number']}` |
            | Sale ID | {inv['sale_id']} |
            | Amount | ₹{inv['total_amount']:.2f} |
            | Payment Method | {inv['payment_method'].capitalize()} |
            | Date | {inv['created_at']} |
            """)
    else:
        st.warning("No invoices yet. Complete a sale from the Billing page first!")
else:
    st.error("Could not connect to backend. Is the server running?")