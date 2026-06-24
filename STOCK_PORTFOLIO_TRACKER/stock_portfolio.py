# ----------------------------------------
# Stock Portfolio Tracker
# CodeAlpha Python Programming Internship
# ----------------------------------------

# Dictionary containing stock names and their prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 320,
    "GOOG": 150,
    "AMZN": 140
}

# Variable to store the total investment value
total_value = 0

print("=" * 40)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 40)

# Display available stocks
print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print("\nEnter your stock details.")
print("Type 'DONE' when you are finished.\n")

# Loop to take user input
while True:
    stock_name = input("Enter Stock Symbol: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found! Please enter a valid stock symbol.\n")
        continue

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity < 0:
            print("Quantity cannot be negative.\n")
            continue

        stock_value = stock_prices[stock_name] * quantity
        total_value += stock_value

        print(f"Value of {stock_name}: ${stock_value}\n")

    except ValueError:
        print("Please enter a valid number for quantity.\n")

# Display total investment
print("=" * 40)
print(f"Total Portfolio Value: ${total_value}")
print("=" * 40)

# Ask the user if they want to save the result
choice = input("\nDo you want to save the portfolio value to a file? (yes/no): ").lower()

if choice == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Tracker\n")
        file.write("=======================\n")
        file.write(f"Total Portfolio Value: ${total_value}\n")

    print("Portfolio saved successfully as 'portfolio.txt'.")

print("\nThank you for using Stock Portfolio Tracker!")