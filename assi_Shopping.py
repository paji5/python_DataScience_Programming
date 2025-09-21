#Wap to simulate a shopping cart system where users can add items,
# remove items , and display current cart contents.


cart = [] 

def add_item(item):
    cart.append(item)
    print(f"{item} added to cart.")

def remove_item(item):
    if item in cart:
        cart.remove(item)
        print(f"{item} removed from cart.")
    else:
        print(f"{item} not found in cart.")

def display_cart():
    if cart:
        print("\nYour Cart Contains:")
        for i, item in enumerate(cart, start=1):
            print(f"{i}. {item}")
    else:
        print("\nYour cart is empty.")

# Main Menu
while True:
    print("\n--- Shopping Cart Menu ---")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Display Cart")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        item = input("Enter item to add: ")
        add_item(item)

    elif choice == "2":
        item = input("Enter item to remove: ")
        remove_item(item)

    elif choice == "3":
        display_cart()

    elif choice == "4":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice, please try again.")
