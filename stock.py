# Task 2: Stock Portfolio Tracker

# Step 1: Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170,
    "MSFT": 320
}

portfolio = {}  # To store user’s stock and quantity
total_value = 0

# Step 2: Take user input
num_stocks = int(input("Enter how many different stocks you have: "))

for i in range(num_stocks):
    stock_name = input(f"\nEnter stock name ({i+1}): ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("⚠️ Stock not found in price list. Skipping...")

# Step 3: Calculate total investment
print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock} → {qty} shares × ${price} = ${value}")

print(f"\n💰 Total Investment Value: ${total_value}")

# Step 4 (Optional): Save to file
save_option = input("\nDo you want to save the result to a file? (yes/no): ").lower()
if save_option == "yes":
    with open("stock_portfolio.txt", "w") as file:
        file.write("--- Stock Portfolio Tracker ---\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            file.write(f"{stock}: {qty} × ${price} = ${value}\n")
        file.write(f"\nTotal Investment Value: ${total_value}\n")
    print("✅ Portfolio saved to 'stock_portfolio.txt' successfully!")
2