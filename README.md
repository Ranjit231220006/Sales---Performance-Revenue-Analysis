# Sales Performance & Revenue Analysis System

A beginner-friendly Python command-line project based on Project 01 in the supplied Python Internship Project Assignments PDF.

## Features
- Product catalogue with product ID, name, unit price and available stock.
- 60 sample sales transactions in CSV format.
- Transaction-wise bill with subtotal, discount and net revenue.
- 5% discount when an individual transaction subtotal is Rs. 10,000 or more.
- Daily revenue summary.
- Product performance ranking.
- Salesperson-wise revenue and best salesperson.
- Validation for dates, product IDs, quantities and stock.
- Rejected transaction log.
- Low-stock alerts (5 or fewer units remaining).
- Saves five report CSV files in the `reports` folder.

## Requirements
- Python 3.8 or newer.
- No external libraries required.

## How to run
1. Download or clone this repository.
2. Extract the ZIP file if downloaded.
3. Open the project folder in VS Code or terminal.
4. Run:

   ```bash
   python main.py
   ```

   On some Windows systems, use `py main.py`.

5. Read the summary in the terminal. Open the `reports` folder to view generated CSV reports.

## Project structure
```text
Sales_Performance_Revenue_Analysis_System/
├── main.py
├── README.md
├── .gitignore
├── data/
│   ├── products.csv
│   └── sales.csv
└── reports/
    └── (CSV reports are generated after running the program)
```

## Discount and stock rules
- A 5% discount is applied when one transaction's subtotal is Rs. 10,000 or more.
- A sale is rejected if its product ID is unknown, quantity is not positive, date is invalid, or quantity exceeds the available stock.
- Rejected records are not included in revenue totals.
- The sample catalogue stock is treated as the opening stock for processing the sample sales file.

## Sample data
The `data` folder contains 10 fictional products and 60 fictional sales records. You can edit the CSV files to test the program. Keep the column headings unchanged.

## Reports generated
- `transaction_bills.csv`
- `daily_revenue_summary.csv`
- `product_performance.csv`
- `salesperson_summary.csv`
- `rejected_records.csv`

## Concepts used
Variables, data types, operators, strings, conditions, loops, lists, dictionaries, functions, exception handling and CSV file handling.

## Note
All names and transactions in the sample dataset are fictional and are provided for learning and demonstration.
