# generate_data.py
from faker import Faker
import pandas as pd
import random

fake = Faker()

# Users
users = [{"user_id": i, "name": fake.name()} for i in range(1, 21)]
pd.DataFrame(users).to_csv("data/users.csv", index=False)

# Products
products = [{"product_id": i, "product_name": fake.word().title(),
             "price": round(random.uniform(50, 2000), 2)} for i in range(1, 16)]
pd.DataFrame(products).to_csv("data/products.csv", index=False)

# Orders
orders = []
for i in range(1, 51):
    user_id = random.randint(1, 20)
    product_id = random.randint(1, 15)
    quantity = random.randint(1, 5)
    price = next(p["price"] for p in products if p["product_id"] == product_id)
    orders.append({"order_id": i, "user_id": user_id, "product_id": product_id,
                   "quantity": quantity, "price": price, "order_date": fake.date_between(start_date='-30d', end_date='today')})
pd.DataFrame(orders).to_csv("data/orders.csv", index=False)

print("Fake data generated in 'data/' folder.")