from database import load_products, save_products

def show_products(products):
    print("\n--- AVAILABLE PRODUCTS ---")
    for p in products:
        print(f"{p['product_id']}. {p['name']} - €{p['price']} (Stock: {p['stock']})")

def checkout():
    products = load_products()
    cart = []
    
    while True:
        show_products(products)
        choice = input("\nEnter product ID (or 'done'): ")

        if choice.lower() == "done":
            break

        product = next((p for p in products if p["product_id"] == choice), None)
        
        if not product:
            print("Invalid ID. Try again.")
            continue

        if product["stock"] <= 0:
            print("Out of stock.")
            continue

        cart.append(product)
        product["stock"] -= 1
        print(f"Added {product['name']} to cart.")

    # Total
    total = sum(p["price"] for p in cart)
    print("\n--- RECEIPT ---")
    for p in cart:
        print(f"- {p['name']} €{p['price']}")
    print(f"TOTAL: €{total}")

    save_products(products)
    print("Stock updated!")

if __name__ == "__main__":
    checkout()
