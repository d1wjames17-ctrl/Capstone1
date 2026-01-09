categories = {
    "Beverages": "BEV",
    "Snacks": "SNK",
    "Frozen Goods": "FRZ",
    "Household Items": "HHD",
    "Personal Care": "PRC"
}
category_count = {prefix: 1000 for prefix in categories.values()} #1000 is the starting code for all the categories
inventory = {} #Dictionary to store all products details
sales = []
sold_category = set() #Set to track categories with sales

def generate_code(category_name): #Generate product code
    prefix = categories[category_name] #Get categories prefix
    category_count[prefix] += 1 #Find the next code number for category
    return f"{prefix}{category_count[prefix]:04d}" #Counter formatted as 4 didgit number

def preload_inventory(): #Preload inventory
    preload_list = [
        ("Coke", "Beverages", 25, 50),
        ("Energy Drink", "Beverages", 35, 30),
        ("Sprite", "Beverages", 25, 40),
        ("Royal", "Beverages", 25, 30),
        ("Chips", "Snacks", 12, 70),
        ("Piattos", "Snacks", 18, 60),
        ("Nova", "Snacks", 20, 55),
        ("Vcut", "Snacks", 20, 45),
        ("Ice Cream", "Frozen Goods", 85, 20),
        ("Frozen Hotdog", "Frozen Goods", 150, 20), 
        ("Frozen Nuggets", "Frozen Goods", 180, 25),
        ("Frozen Siomai", "Frozen Goods", 120, 30),
        ("Laundry Soap", "Household Items", 10, 80),
        ("Bleach", "Household Items", 60, 50),
        ("Dishwashing Liquid", "Household Items", 35, 40),
        ("Fabric Conditioner", "Household Items", 8, 70),
        ("Shampoo", "Personal Care", 6, 100),
        ("Toothpaste", "Personal Care", 25, 50),
        ("Soap", "Personal Care", 5, 120),
        ("Mouthwash", "Personal Care", 55, 25),
    ]
    for name, category, price, stocks in preload_list:
        code = generate_code(category)
        inventory[code] = { #Store all products details
            "name" : name,
            "category" : category,
            "price" : price,
            "stocks" : stocks
        }
def display_menu(): #Display Main Menu
    print("\n=========================================")
    print("=== Grocery Inventory And Sales System ===")
    print("=========================================")
    print("1 - Add Product")
    print("2 - Add Sales Products")
    print("3 - View All Products")
    print("4 - View All Product by Category")
    print("5 - View Sales Log")
    print("6 - Edit Product")
    print("7 - Delete Product")
    print("8 - Reports")
    print("0 - Exit")

def add_product(): #Add Product
    print("\n=== ADD PRODUCT ===")
    name = input("\nEnter product name: ")
    print("\nSelect category: ")
    for c, category in enumerate(categories.keys(), start=1): #Loop that will get all the categories choices
        print(f"- {category}")
    category_name = input("Enter category number: ")
    if category_name not in categories:
        print("Invalid choice! Try Again...")
        return
    price = int(input("Enter product price: "))
    stocks = int(input("Enter product quantity: "))
    code = generate_code(category_name)
    inventory[code] = {
        "name" : name,
        "category" : category_name,
        "price" : price,
        "stocks" : stocks
    }
    print(f"\nProduct {name} successfully added! Code {code}")
    input("\nPress Enter to continue...")

def add_sales(): #Add Sales Transaction
    print("\n=== Add Sales Transaction ===")
    code = input("Enter product code: ")
    if code not in inventory:
        print("Product codenot found!")
        input("\nPress Enter to continue...")
        return
    product = inventory[code]
    quantity = int(input("Enter quantity sold: "))
    if quantity > product['stocks']:
        print("Insufficient stock!")
        input("Press Enter to continue...")
        return
    total = product['price'] * quantity
    product['stocks'] -= quantity
    sales.append((code, quantity, total))  # Record sale as (code, quantity, total)
    sold_category.add(product['category'])
    print(f"Product: {product['name']} | Stocks: {product['stocks']} | Price: {product['price']}")#Formative output for sold products
    print(f"\nSale Recorded! Total Ammount: {total}")
    input("\nPress Enter to continue...")

def all_products(): #View All Products
    print("\n=== All PRODUCTS ===")
    print("\nCode\t\tName\t\t\tCategory\t\tPrice\tStocks")
    print("-------------------------------------------------------------------------------")
    if not inventory:
        print("No inventory available.")
        return
    for code, prod in inventory.items():#Using code to print all of the products and put it in a "prod" variable
        print(f"{code:<15}{prod['name']:<25}{prod['category']:<25}{prod['price']:<10}{prod['stocks']}")#Display All Products
    input("\nPress Enter to continue...")
preload_inventory()

def all_prod_by_category(): #View All Products by Category
    print("\n=== VIEW ALL PRODUCTS by CATEGORY ===")
    print("\n--- Beverages ---")
    for code, prod in inventory.items(): #Loop to print all of the products by category
        if prod['category'] == "Beverages": #Check if the product category is same as the selected category
            print(f"{code} - {prod['name']:<20} | Stocks: {prod['stocks']}")
    print("\n--- Snacks ---")
    for code, prod in inventory.items():
        if prod['category'] == "Snacks":
            print(f"{code} - {prod['name']:<20} | Stocks: {prod['stocks']}")
    print("\n--- Frozen Goods ---")
    for code, prod in inventory.items():
        if prod['category'] == "Frozen Goods":
            print(f"{code} - {prod['name']:<20} | Stocks: {prod['stocks']}")
    print("\n--- Household Items ---")
    for code, prod in inventory.items():
        if prod['category'] == "Household Items":
            print(f"{code} - {prod['name']:<20} | Stocks: {prod['stocks']}")
    print("--- Personal Care ---")
    for code, prod in inventory.items():
        if prod['category'] == "Personal Care":
            print(f"{code} - {prod['name']:<20} | Stocks: {prod['stocks']}")
    input("\nPress Enter to continue...")

def sales_log(): #View Sales Log
    print("\n=== SALES LOG ===")
    if not sales:
        print("No sales recorded!")
        input("Press Enter to continue...")
        return
    for code, quantity, total in sales: #to print all off the sold products
        print(f"{code} | Stocks:{quantity} | Total:{total}")
        input("\nPress Enter to continue...")

def edit_prod(): #Edit Product Details
    print("\n===EDIT PRODUCT ===")
    code = input("Enter product code to edit: ")
    if code not in inventory:
        print("Code not found!")
        return
    print(f"Editing Product: {inventory[code]['name']}")
    print("1 - Edit Name (No password required)")
    print("2 - Edit Price (Admin password required)")
    print("3 - Edit Quantity (Admin password required)")
    choice = int(input("Select field to edit: "))
    if choice == 1:
        new_name = input("\nEnter new product name: ")
        inventory[code]['name'] = new_name #Store new name and find the name using its code
        print("Product updated successfully!")
        input("\nPress Enter to continue...")
    elif choice in [2, 3]: #Price and Quantity need admin password
        password = input("\nEnter admin password: ")
        if password != "admin123":
            print("Incorrect password! Access denied.")
            input("Press Enter to continue...")
        elif choice == 2:
            new_price = int(input("New price: "))
            inventory[code]['price'] = new_price #Store new price and find the price using its code
            print("Product updated successfully!")
            input("Press Enter to continue...")
        elif choice == 3:
            new_quantity = int(input("New quantity: "))
            inventory[code]['stocks'] = new_quantity #Store new quantity and the quantity using its code
            print("Product updated successfully!")
            input("Press Enter to continue...")
    else:
        print("Invalid choice! Try again...")
    
def delete_prod(): #Delete Products
    print("\n=== DELETE PRODUCT ===")
    code = input("\nEnter product code to delete: ")
    prod = inventory[code]
    if prod['stocks'] > 0:
        print("Cannot delete! Stock must be zero.")
    else:
        del inventory[code]
        print("Product successfully deleted!")
        input("\nPress Enter to continue...")

def report():
    print("\n=== REPORT ===")
    print(f"Total Products: {len(inventory)}")
    print(f"Total Sales Ammount: {len(sales)}")
    total_val = sum(total for _, _, total in sales)
    print(f"Total Valution: {total_val}")
    print("Categories Sold Today: ")
    for category in sold_category: #Display all of the recorded category sold
        print(f"- {category}")
    input("\nPress Enter to continue...")
while True:
    display_menu()
    choice = int(input("\nSelect an option: "))
    if choice == 1:
        add_product()
    elif choice == 2:
        add_sales()
    elif choice == 3:
        all_products()
    elif choice == 4:
        all_prod_by_category()
    elif choice == 5:
        sales_log()
    elif choice == 6:
        edit_prod()
    elif choice == 7:
        delete_prod()
    elif choice == 8:
        report()
    elif choice == 0:
        print("Exiting the program...")
        break
    else:
        print("Invalid option! Try again...")