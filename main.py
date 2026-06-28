class Store:
    def __init__(self):
        self.users = []
        self.products = []
        self.orders = []

    # Customer methods
    def add_user(self, user):
        customer = self.get_user(user.name)

        if customer is not None:
            print(f"User [{user.name}], already exists!")
            return

        self.users.append(user)
        print(f"User [{user.name}], has been added!")

    def remove_user(self, user):
        customer = self.get_user(user.name)

        if customer is not None:
            self.users.remove(customer)
            print(f"User [{user.name}], has been removed!")
            return

        print(f"User [{user.name}], was not found!")
        return None

    def get_user(self, name):
        for customer in self.users:
            if customer.name == name:
                return customer
        return None

    # Product methods
    def add_product(self, new_product, quantity):
        product = self.get_product(new_product.item_name)
        if product is None:
            self.products.append(new_product)
            new_product.stock = quantity
            print(f"Product {new_product.item_name} has been added with quantity of {quantity}")
            return

        product.stock += quantity
        print(f"item {product.item_name} already exists | current quantity: {product.stock}")

    def remove_product(self, removed_product):
        product = self.get_product(removed_product.item_name)
        if product is None:
            print(f"Product [{removed_product.item_name}] was not found!")
            return
        self.products.remove(product)
        print(f"Product [{product.item_name}] has been removed!")

    def get_product(self, item_name):
        for product in self.products:
            if product.item_name == item_name:
                return product
        return None

    # Order methods
    def add_order(self, customer, item_name, quantity):
        user = self.get_user(customer)
        if user is not None:
            product = self.get_product(item_name)
            if product is not None:
                stock = product.get_stock()
                if quantity > stock:
                    print(f"Product {item_name} is low on stock - current stock:{stock}")
                    return

                order = Order(item_name, quantity)
                self.orders.append(order)
                product.reduce_stock(quantity)
                return

            print(f"Product {item_name} not found.")
            return

        print(f"User {customer} not found.")

# ---------------------------------------------------------------

class Product:
    def __init__(self, item_name, stock, price):
            if stock < 0:
                raise ValueError("Stock cannot be negative.")

            if price < 0:
                raise ValueError("Price cannot be negative.")

            self.item_name = item_name
            self.stock = stock
            self.price = price

    def add_stock(self, new_stock):
        if new_stock <= 0:
            print("To add a new stock it must be greater than 0!")
            return

        old_stock = self.stock
        self.stock += new_stock
        print(f"[{self.item_name}] old stock was [{old_stock}], now it has [{self.stock}]")

    def reduce_stock(self, reduced_stock):
        if self.stock < reduced_stock:
            print(f"Cannot reduce current stock is [{self.stock}], and the reduced amount [{reduced_stock}].")
            return

        if reduced_stock <= 0:
            print("To reduce the stock it must be greater than 0!")
            return

        before_reduce = self.stock
        self.stock -= reduced_stock
        print(f"{self.item_name}, stock before reducing: [{before_reduce}], | stock after reducing: [{self.stock}]")

    def get_stock(self):
        return self.stock

# ---------------------------------------------------------------

class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = []

# ---------------------------------------------------------------

class Order:
    def __init__(self, item_name, quantity):
        self.item_name = item_name
        self.quantity = quantity
