import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_data():
    orders = pd.read_csv(ROOT / "data" / "orders.csv", parse_dates=["order_date"])
    customers = pd.read_csv(ROOT / "data" / "customers.csv", parse_dates=["signup_date"])
    return orders, customers

def clean_orders(orders):
    df = orders.copy()
    df["order_id"] = df["order_id"].astype(str).str.strip()
    df["customer_id"] = df["customer_id"].astype(str).str.strip()
    df["net_revenue"] = pd.to_numeric(df["net_revenue"], errors="coerce")
    df = df.drop_duplicates(subset=["order_id"])
    df = df.dropna(subset=["order_id", "customer_id", "order_date", "net_revenue"])
    df = df[df["quantity"] > 0]
    df = df[df["unit_price"] >= 0]
    return df

def main():
    orders, customers = load_data()
    clean = clean_orders(orders)
    (ROOT / "reports").mkdir(exist_ok=True)
    clean.to_csv(ROOT / "reports" / "clean_orders.csv", index=False)
    print(f"Input rows: {len(orders)} | Clean rows: {len(clean)}")

if __name__ == "__main__":
    main()
