products = {
    "laptop": 899.99,
    "phone": 699.99,
    "headphones": 129.99,
    "keyboard": 79.99,
    "mouse": 39.99,
    "monitor": 249.99,
    "backpack": 49.99,
    "usb cable": 14.99
}

cart = []

print("================================")
print("       ONLINE SHOPPING CART")
print("================================")

while True:
    print("\nAvailable Products:")

    for product, price in products.items():
        print(f"{product.title():15} ${price:.2f}")

    print("\nOptions:")
    print("1. Add item to cart")
    print("2. Remove item from cart")
    print("3. View cart")
    print("4. Checkout")
    print("5. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        item = input("Enter the product you want to add: ").lower()

        if item in products:
            cart.append(item)
            print(f"{item.title()} has been added to your cart.")
        else:
            print("That product is not available.")

    elif choice == "2":
        item = input("Enter the product you want to remove: ").lower()

        if item in cart:
            cart.remove(item)
            print(f"{item.title()} has been removed from your cart.")
        else:
            print("That item is not in your cart.")

    elif choice == "3":
        print("\n========== YOUR CART ==========")

        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            total = 0

            for item in cart:
                print(f"{item.title():15} ${products[item]:.2f}")
                total += products[item]

            print("--------------------------------")
            print(f"Subtotal:        ${total:.2f}")

    elif choice == "4":
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            subtotal = 0

            print("\n========== CHECKOUT ==========")

            for item in cart:
                print(f"{item.title():15} ${products[item]:.2f}")
                subtotal += products[item]

            tax = subtotal * 0.0825
            total = subtotal + tax

            print("--------------------------------")
            print(f"Subtotal:        ${subtotal:.2f}")
            print(f"Tax:             ${tax:.2f}")
            print(f"Total:           ${total:.2f}")

            confirm = input("\nConfirm purchase? (yes/no): ").lower()

            if confirm == "yes":
                print("\nPurchase completed!")
                print("Thank you for shopping with us!")
                cart.clear()
            else:
                print("Purchase cancelled.")

    elif choice == "5":
        print("Thanks for shopping. Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")
