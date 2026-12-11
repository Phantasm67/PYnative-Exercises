product = {"id": 101, "name": "Laptop", "price": 999, "stock": 50, "warehouse": "A3"}
remove = ["stock", "warehouse"]

for key in remove:
    product.pop(key)

print(product)