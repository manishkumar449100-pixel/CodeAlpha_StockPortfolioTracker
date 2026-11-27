# CodeAlpha - Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")
for stock, price in stocks.items():
    print(f"{stock} : ${price}")

while True:
    stock_name = input("\nEnter stock name (or 'done'): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("Invalid stock name! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            continue

        investment = stocks[stock_name] * quantity

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        total_investment += investment

        print(f"{stock_name} added successfully!")
        print(f"Investment: ${investment}")

    except ValueError:
        print("Please enter a valid number.")

print("\n========== PORTFOLIO SUMMARY ==========")

if not portfolio:
    print("No stocks added.")
else:
    for stock, quantity in portfolio.items():
        price = stocks[stock]
        value = price * quantity

        print(f"{stock} | Quantity: {quantity} | "
              f"Price: ${price} | Value: ${value}")

    print("--------------------------------------")
    print(f"Total Investment: ${total_investment}")

print("======================================")
print("Thank you for using Stock Portfolio Tracker!")