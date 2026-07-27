# Dictionary to store product quantities
inventory = {}


# Function to add stock
def add_stock():
    product = input("Enter product name: ").split()
    quantity = list(map(int,input("enter the numbers:").split()))

    # if quantity < 0:
    #     raise ValueError("Quantity cannot be negative.")

    # if product in inventory:
    #     inventory[product] += quantity
    # else:
    #     inventory[product] = quantity

    if len(products) != len(quantities):
         raise ValueError("number of products and quantities must be equal.")
    
    for product,quantity in zip(products,quantities):
        if quantity < 0:
            raise ValueError("quantity cannot be negative.")
        
        if product in inventory:
            inventory[product] += quantity
        else:
            inventory[product] = quantity


    print("Stock added successfully.\n")


# Function to sell products
def sell_product():
    # product = input("Enter product name: ")
    # quantity = int(input("Enter quantity to sell: "))

    # if quantity < 0:
    #     raise ValueError("Quantity cannot be negative.")

    # if product not in inventory:
    #     print("Product not found.\n")
    #     return                                                                                            

    # if quantity > inventory[product]:
    #     raise ValueError("Selling quantity exceeds available stock.")

    # inventory[product] -= quantity

     products = input("enter product names:").split()
     quantities = list(map(int,input("enter quantities to sell:").split()))

     if len(products) != len(quantities):
      raise ValueError("mumber of products and quantities must be equal.")

     for product , quantity in zip(products , quantities):
         
         if quantity < 0:
             raise ValueError("quantity cannot be negative.")
         
         if product not in inventory:
             print(f"{product}not found.")
             continue
         if quantity >inventory[product]:
             print(f"not enough stock for {products}.")
             continue
         
         inventory[product] -= quantity

         print("Product sold successfully.\n")


# Function to display inventory
def display_inventory():
    if not inventory:
        print("Inventory is empty.\n")
    else:
        print("\nInventory:")
        for product, quantity in inventory.items():
            print(f"{product}: {quantity}")
        print()


# Function to save inventory to a file
def save_inventory():
    with open("inventory.txt", "w") as file:
        for product, quantity in inventory.items():
            file.write(f"{product}: {quantity}\n")

    print("Inventory saved to inventory.txt\n")


# Menu-driven program
while True:
    print("1. Add Stock")
    print("2. Sell Product")
    print("3. Display Inventory")
    print("4. Save Inventory to File")
    print("5. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            add_stock()
        elif choice == "2":
            sell_product()
        elif choice == "3":
            display_inventory()
        elif choice == "4":
            save_inventory()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice.\n")

    except ValueError as e:
        print("Error:", e)