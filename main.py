from pyscript import document


def calculate_total(event):
    food = document.querySelector("#food").value.lower().strip()
    qty_input = document.querySelector("#qty").value
    output = document.querySelector("#output")

    try:
        quantity = int(qty_input)

        if quantity <= 0:
            output.innerText = "Quantity must be at least 1."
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
                output.innerText = "Item not available."

            if price > 0:
                total = price * quantity

                #discounts
                if total >= 200:
                    total = total * 0.90  #10% discount
                elif total >= 100:
                    total = total * 0.95  #5% discount
                else:
                    total = total         #no discount

                #rounded up,no decimals
                output.innerText = f"Total: {round(total, 2)}"

#if the user types something that isnt a number
    except ValueError:
        output.innerText = "Please enter numbers only."
