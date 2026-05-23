# ── API Config ───────────────────────────────
BASE_URL = "http://127.0.0.1:8000"

# ── API Endpoints ────────────────────────────
PRODUCTS_URL = f"{BASE_URL}/products/"
SALES_URL = f"{BASE_URL}/sales/"
INVOICES_URL = f"{BASE_URL}/invoices/"

# ── App Config ───────────────────────────────
APP_TITLE = "StockSync"
APP_ICON = "🛒"
LOW_STOCK_THRESHOLD = 10

# ── Payment Methods ──────────────────────────
PAYMENT_METHODS = ["cash", "digital", "credit"]