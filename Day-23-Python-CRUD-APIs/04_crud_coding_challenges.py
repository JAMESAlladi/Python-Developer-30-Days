# Day 23 - CRUD Coding Challenges

products = []

# Challenge 1: Create a product
def create_product(product_id, name, price):
    product = {
        "id": product_id,
        "name": name,
        "price": price
    }
    products.append(product)
    print("Product created successfully!")


# Challenge 2: Read all products
def read_products():
    print("\nProduct List:")
    for product in products:
        print(product)


# Challenge 3: Update product price
def update_price(product_id, new_price):
    for product in products:
        if product["id"] == product_id:
            product["price"] = new_price
            print("Product price updated!")
            return

    print("Product not found!")


# Challenge 4: Delete a product
def delete_product(product_id):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            print("Product deleted!")
            return

    print("Product not found!")


# Challenge 5: Test all CRUD operations
create_product(101, "Laptop", 50000)
create_product(102, "Mobile", 20000)
create_product(103, "Keyboard", 1500)

read_products()

update_price(101, 55000)
read_products()

delete_product(102)
read_products()
