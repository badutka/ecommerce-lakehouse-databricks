import pandas as pd
import random
from datetime import datetime, timedelta
import os

# -----------------------
# Configuration
# -----------------------
NUM_CUSTOMERS = 200
NUM_PRODUCTS = 50
NUM_ORDERS = 1000

OUTPUT_DIR = "../data"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -----------------------
# Helper functions
# -----------------------
def random_date(start, end):
    """Return a random datetime between start and end."""
    delta = end - start
    random_seconds = random.randrange(int(delta.total_seconds()))
    return start + timedelta(seconds=random_seconds)

# -----------------------
# Customers
# -----------------------
countries = [
    "USA", "Germany", "France", "UK", "Poland",
    "Spain", "Italy", "Netherlands", "Canada", "Australia"
]
segments = ["standard", "premium", "vip"]

customers = []
for i in range(1, NUM_CUSTOMERS + 1):
    signup = random_date(datetime(2021,1,1), datetime(2023,12,31))
    customers.append({
        "customer_id": i,
        "signup_date": signup.date(),
        "country": random.choice(countries),
        "segment": random.choice(segments)
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv(f"{OUTPUT_DIR}/customers.csv", index=False)

# -----------------------
# Products
# -----------------------
categories = ["Electronics","Books","Home","Clothing","Sports","Beauty"]

products = []
for i in range(1, NUM_PRODUCTS + 1):
    price = round(random.uniform(5, 500), 2)
    products.append({
        "product_id": i,
        "product_name": f"Product_{i}",
        "category": random.choice(categories),
        "price": price
    })

products_df = pd.DataFrame(products)
products_df.to_csv(f"{OUTPUT_DIR}/products.csv", index=False)

# -----------------------
# Orders
# -----------------------
statuses = ["completed", "completed", "completed", "shipped", "cancelled"]

orders = []
for i in range(1, NUM_ORDERS + 1):
    order_ts = random_date(datetime(2023,1,1), datetime(2024,12,31))
    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, NUM_CUSTOMERS),
        "order_timestamp": order_ts,
        "status": random.choice(statuses)
    })

orders_df = pd.DataFrame(orders)
orders_df.to_csv(f"{OUTPUT_DIR}/orders.csv", index=False)

# -----------------------
# Order Items
# -----------------------
order_items = []
for order_id in orders_df["order_id"]:
    num_items = random.randint(1,5)
    chosen_products = random.sample(list(products_df["product_id"]), num_items)
    for product_id in chosen_products:
        price = float(products_df.loc[products_df.product_id==product_id, "price"].values[0])
        order_items.append({
            "order_id": order_id,
            "product_id": product_id,
            "quantity": random.randint(1,4),
            "price": price
        })

order_items_df = pd.DataFrame(order_items)
order_items_df.to_csv(f"{OUTPUT_DIR}/order_items.csv", index=False)

# -----------------------
# Done
# -----------------------
print("Dataset generated successfully:")
print(f"Customers: {len(customers_df)}")
print(f"Products: {len(products_df)}")
print(f"Orders: {len(orders_df)}")
print(f"Order items: {len(order_items_df)}")