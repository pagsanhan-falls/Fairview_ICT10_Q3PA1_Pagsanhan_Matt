
print("Menu: Siomai (20), Kwek Kwek (15), Pizza (50), Champorado (30), Cheeze Sticks (25)")

try:
    food = input("Enter food item: ").lower().strip()
    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be at least 1.")
    else:
        if food == "siomai":
            price = 20
        elif food == "kwek kwek":
            price = 15
        elif food == "pizza":
            price = 50
        elif food == "champorado":
            price = 30
        elif food == "cheeze sticks":
            price = 25
        else:
            price = 0
            print("Item not available.")

        if price > 0:
            total = price * quantity

            # Rule: Apply discounts
            if total >= 200:
                total = total * 0.90  #10% discount
            elif total >= 100:
                total = total * 0.95  #5% discount
            else:
                total = total         #no discount

            #rounded up,no decimals
            print("Total:", round(total, 2))

#if the user types something that isnt a number
except ValueError:
    print("Please enter numbers only.")