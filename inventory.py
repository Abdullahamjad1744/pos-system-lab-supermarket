from database import load_products, save_products
from datetime import datetime, timedelta

def show_inventory():
    products = load_products()
    print("\n--- INVENTORY LIST ---")
    for p in products:
        print(f"{p['product_id']}. {p['name']} | Stock: {p['stock']} | Expiry: {p['expiry_date']}")

def check_expired_items():
    products = load_products()
    today = datetime.today()

    print("\n--- EXPIRED ITEMS ---")
    for p in products:
        expiry = datetime.strptime(p["expiry_date"], "%Y-%m-%d")
        if expiry < today:
            print(f"{p['name']} expired on {p['expiry_date']}")

def check_near_expiry(days=7):
    products = load_products()
    today = datetime.today()
    limit = today + timedelta(days=days)

    print(f"\n--- ITEMS EXPIRING IN NEXT {days} DAYS ---")
    for p in products:
        expiry = datetime.strptime(p["expiry_date"], "%Y-%m-%d")
        if today <= expiry <= limit:
            print(f"{p['name']} expires on {p['expiry_date']}")

def low_stock_alert(threshold=5):
    products = load_products()

    print(f"\n--- LOW STOCK (Less than {threshold}) ---")
    for p in products:
        if p["stock"] < threshold:
            print(f"{p['name']} - Stock: {p['stock']}")

def update_stock(product_id, new_stock):
    products = load_products()

    for p in products:
        if p["product_id"] == product_id:
            p["stock"] = new_stock
            save_products(products)
            print(f"Updated stock for {p['name']} to {new_stock}")
            return

    print("Product ID not found.")
