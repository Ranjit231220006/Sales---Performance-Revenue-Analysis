"""
Sales Performance & Revenue Analysis System
Run: python main.py
Uses only Python standard-library modules.
"""

import csv
import os
from datetime import datetime
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
DISCOUNT_THRESHOLD = 10000
DISCOUNT_RATE = 0.05


def load_products():
    products = {}
    path = os.path.join(DATA_DIR, "products.csv")
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            products[row["product_id"]] = {
                "name": row["product_name"],
                "price": float(row["unit_price"]),
                "stock": int(row["available_quantity"])
            }
    return products


def read_sales():
    path = os.path.join(DATA_DIR, "sales.csv")
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_csv(filename, headers, rows):
    os.makedirs(REPORT_DIR, exist_ok=True)
    path = os.path.join(REPORT_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)
    return path


def process_sales(products, sales):
    accepted, rejected = [], []
    stock = {pid: item["stock"] for pid, item in products.items()}

    for row in sales:
        tid = row.get("transaction_id", "").strip()
        pid = row.get("product_id", "").strip()
        try:
            sale_date = datetime.strptime(row["date"], "%Y-%m-%d").date()
            quantity = int(row["quantity"])
            salesperson = row["salesperson"].strip()
            if not tid or not salesperson:
                raise ValueError("Transaction ID and salesperson are required")
            if pid not in products:
                raise ValueError("Unknown product ID")
            if quantity <= 0:
                raise ValueError("Quantity must be greater than zero")
            if quantity > stock[pid]:
                raise ValueError("Sale quantity exceeds available stock")

            product = products[pid]
            subtotal = product["price"] * quantity
            discount = subtotal * DISCOUNT_RATE if subtotal >= DISCOUNT_THRESHOLD else 0
            net = subtotal - discount
            stock[pid] -= quantity

            accepted.append({
                "transaction_id": tid, "date": sale_date.isoformat(),
                "product_id": pid, "product_name": product["name"],
                "quantity": quantity, "salesperson": salesperson,
                "unit_price": product["price"], "subtotal": subtotal,
                "discount": discount, "net_revenue": net
            })
        except (ValueError, KeyError) as error:
            rejected.append([tid or "Unknown", str(error)])

    return accepted, rejected, stock


def build_reports(products, accepted, rejected, stock):
    daily = defaultdict(float)
    product_totals = defaultdict(float)
    salesperson_totals = defaultdict(float)
    product_units = defaultdict(int)

    for sale in accepted:
        daily[sale["date"]] += sale["net_revenue"]
        product_totals[sale["product_name"]] += sale["net_revenue"]
        product_units[sale["product_name"]] += sale["quantity"]
        salesperson_totals[sale["salesperson"]] += sale["net_revenue"]

    bill_rows = []
    for s in accepted:
        bill_rows.append([
            s["transaction_id"], s["date"], s["product_id"], s["product_name"],
            s["quantity"], f'{s["unit_price"]:.2f}', f'{s["subtotal"]:.2f}',
            f'{s["discount"]:.2f}', f'{s["net_revenue"]:.2f}', s["salesperson"]
        ])

    daily_rows = [[d, f"{amount:.2f}"] for d, amount in sorted(daily.items())]
    product_rows = [
        [name, units, f"{product_totals[name]:.2f}"]
        for name, units in sorted(product_units.items(), key=lambda x: product_totals[x[0]], reverse=True)
    ]
    people_rows = [
        [name, f"{amount:.2f}"]
        for name, amount in sorted(salesperson_totals.items(), key=lambda x: x[1], reverse=True)
    ]
    rejected_rows = rejected

    write_csv("transaction_bills.csv",
              ["transaction_id","date","product_id","product_name","quantity","unit_price","subtotal","discount","net_revenue","salesperson"],
              bill_rows)
    write_csv("daily_revenue_summary.csv", ["date","net_revenue"], daily_rows)
    write_csv("product_performance.csv", ["product_name","units_sold","net_revenue"], product_rows)
    write_csv("salesperson_summary.csv", ["salesperson","net_revenue"], people_rows)
    write_csv("rejected_records.csv", ["transaction_id","rejection_reason"], rejected_rows)

    print("\n" + "=" * 58)
    print("          SALES PERFORMANCE & REVENUE REPORT")
    print("=" * 58)
    print(f"Accepted transactions : {len(accepted)}")
    print(f"Rejected transactions : {len(rejected)}")
    print(f"Gross revenue         : Rs. {sum(s['subtotal'] for s in accepted):,.2f}")
    print(f"Total discounts       : Rs. {sum(s['discount'] for s in accepted):,.2f}")
    print(f"Net revenue           : Rs. {sum(s['net_revenue'] for s in accepted):,.2f}")

    print("\nTOP PRODUCTS")
    if product_rows:
        for name, units, revenue in product_rows[:5]:
            print(f"  {name:<18} Units: {units:<4} Revenue: Rs. {float(revenue):,.2f}")
    else:
        print("  No valid sales available.")

    print("\nSALESPERSON PERFORMANCE")
    if people_rows:
        for name, revenue in people_rows:
            print(f"  {name:<18} Rs. {float(revenue):,.2f}")
        print(f"\nBest salesperson: {people_rows[0][0]}")
    else:
        print("  No salesperson data available.")

    print("\nLOW STOCK ALERTS")
    found = False
    for pid, product in products.items():
        if stock[pid] <= 5:
            print(f"  {product['name']} ({pid}) - only {stock[pid]} left")
            found = True
    if not found:
        print("  No products have 5 or fewer units remaining.")

    print("\nReports saved in the 'reports' folder:")
    for name in ["transaction_bills.csv", "daily_revenue_summary.csv",
                 "product_performance.csv", "salesperson_summary.csv", "rejected_records.csv"]:
        print("  - " + name)
    print("=" * 58)


def main():
    print("=" * 58)
    print("       SALES PERFORMANCE & REVENUE ANALYSIS SYSTEM")
    print("=" * 58)
    print("Discount rule: 5% discount on subtotal of Rs. 10,000 or more.")
    try:
        products = load_products()
        sales = read_sales()
        accepted, rejected, stock = process_sales(products, sales)
        build_reports(products, accepted, rejected, stock)
    except FileNotFoundError as error:
        print("Required data file not found:", error)
        print("Please keep the data folder beside main.py.")
    except Exception as error:
        print("Something went wrong:", error)


if __name__ == "__main__":
    main()
