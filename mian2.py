actual_cost = float(input("Enter the actual cost: "))
selling_price = float(input("Enter the selling price: "))

if selling_price > actual_cost:
    amount = selling_price - actual_cost
    print("Profit: {0}".format(amount))
else:
    amount = actual_cost - selling_price
    print("Loss: {0}".format(amount))