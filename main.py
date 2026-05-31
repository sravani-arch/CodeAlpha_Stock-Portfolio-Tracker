# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 130
}

total_investment = 0

# Number of different stocks
n = int(input("Enter number of stocks you want to buy: "))

for i in range(n):
    stock_name = input("\nEnter stock name (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print(f"{stock_name}: {quantity} shares × ${stock_prices[stock_name]} = ${investment}")
    else:
        print("Stock not found!")

print("\nTotal Investment Value = $", total_investment)

# Optional: Save result to a text file
save = input("Do you want to save the result? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write(f"Total Investment Value = ${total_investment}")
    print("Result saved in portfolio.txt")
