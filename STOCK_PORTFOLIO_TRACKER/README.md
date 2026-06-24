# 📈 Stock Portfolio Tracker

## 📌 Project Description

The Stock Portfolio Tracker is a simple Python application developed as part of the **CodeAlpha Python Programming Internship**.

This project allows users to calculate the total value of their stock portfolio using predefined stock prices. Users enter stock symbols and the number of shares they own, and the program computes the total investment value. The application also provides an option to save the portfolio summary to a text file.

---

## ✨ Features

- Stores stock prices using a Python dictionary.
- Displays available stocks.
- Accepts multiple stock entries from the user.
- Calculates the value of each stock.
- Calculates the total portfolio value.
- Handles invalid stock symbols.
- Handles invalid quantity inputs.
- Saves the portfolio value to a text file.

---

## 🛠 Technologies Used

- Python 3
- Dictionary
- Loops
- Conditional Statements
- Exception Handling
- File Handling

---

## 📂 Project Structure

```
STOCK_PORTFOLIO_TRACKER/
│
├── stock_portfolio.py
├── portfolio.txt      (Generated after saving)
└── README.md
```

---

## ▶️ How to Run

1. Open the terminal or PowerShell.
2. Navigate to the project folder.

```bash
cd STOCK_PORTFOLIO_TRACKER
```

3. Run the program.

```bash
py stock_portfolio.py
```

---

## 💻 Sample Output

```
========================================
      STOCK PORTFOLIO TRACKER
========================================

Available Stocks:
AAPL : $180
TSLA : $250
MSFT : $320
GOOG : $150
AMZN : $140

Enter your stock details.
Type 'DONE' when you are finished.

Enter Stock Symbol: AAPL
Enter Quantity: 2
Value of AAPL: $360

Enter Stock Symbol: TSLA
Enter Quantity: 3
Value of TSLA: $750

========================================
Total Portfolio Value: $1110
========================================

Do you want to save the portfolio value to a file? (yes/no): yes

Portfolio saved successfully as 'portfolio.txt'.
```

---

## 🎯 Learning Outcomes

Through this project, I learned:

- Working with Python dictionaries.
- Taking user input.
- Using loops and conditional statements.
- Performing arithmetic calculations.
- Handling invalid inputs using exception handling.
- Reading from and writing to files.

---

## 📖 Future Improvements

- Integrate real-time stock prices using a Stock Market API.
- Store user portfolios in a database.
- Add profit/loss calculation.
- Build a graphical user interface (GUI).
- Display charts for portfolio analysis.

---
