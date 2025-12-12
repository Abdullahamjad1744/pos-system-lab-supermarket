import csv

PRODUCT_FILE = "products.csv"

def load_products():
    products = []
    with open(PRODUCT_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["price"] = float(row["price"])
            row["stock"] = int(row["stock"])
            products.append(row)
    return products

def save_products(products):
    with open(PRODUCT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["product_id", "name", "category", "price", "stock", "expiry_date"])
        writer.writeheader()
        writer.writerows(products)
