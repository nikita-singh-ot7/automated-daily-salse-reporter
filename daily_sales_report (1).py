import os
import csv
from datetime import datetime


def create_sample_input_csv(input_file_path):
    """Creates a sample raw_sales.csv file if it does not already exist."""
    if not os.path.exists(input_file_path):
        sample_rows = [
            ["Transaction ID", "Product Name", "Category", "Quantity", "Unit Price"],
            [1001, "Wireless Mouse", "Electronics", 5, 25.00],
            [1002, "Office Chair", "Furniture", 2, 150.00],
            [1003, "Mechanical Keyboard", "Electronics", 3, 80.00],
            [1004, "Desk Lamp", "Furniture", 4, 35.50],
            [1005, "Water Bottle", "Lifestyle", 10, 15.00],
            [1006, "Bluetooth Speaker", "Electronics", 1, 45.00],
        ]
        with open(input_file_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerows(sample_rows)
        print(f"Created sample input file: '{input_file_path}'")


def load_sales_from_csv(input_file_path):
    """Reads raw sales rows from an external CSV file, skipping the header row."""
    raw_data = []

    if not os.path.exists(input_file_path):
        raise FileNotFoundError(f"Input file not found: '{input_file_path}'")

    with open(input_file_path, mode="r", newline="", encoding="utf-8") as csv_file:
        reader = csv.reader(csv_file)
        header = next(reader, None)  # Skip the header row

        for row in reader:
            if row:  # Ignore completely blank lines
                raw_data.append(row)

    return raw_data


def format_currency(amount):
    """Formats a numeric value using standard ASCII characters for universal compatibility."""
    return f"Rs. {amount:,.2f}"


def calculate_transaction_totals(sales_data):
    """Validates raw rows and calculates total revenue for each transaction."""
    processed_transactions = []

    for row in sales_data:
        if len(row) != 5:
            print(f"Skipping malformed row: {row}")
            continue

        tx_id, product, category, quantity, unit_price = row

        try:
            tx_id = int(tx_id)
            quantity = int(quantity)
            unit_price = float(unit_price)
            if quantity < 0 or unit_price < 0:
                print(f"Skipping row with negative values: {row}")
                continue
        except (ValueError, TypeError):
            print(f"Skipping row with invalid numeric types: {row}")
            continue

        revenue = round(quantity * unit_price, 2)
        processed_transactions.append([tx_id, product.strip(), category.strip(), quantity, unit_price, revenue])

    return processed_transactions


def generate_aggregate_metrics(processed_transactions):
    """Computes high-level daily KPIs: Total Orders, Total Revenue, and Average Order Value."""
    total_orders = len(processed_transactions)
    total_revenue = sum(row[5] for row in processed_transactions)
    average_order_value = total_revenue / total_orders if total_orders > 0 else 0.0

    return {
        "Total Orders": total_orders,
        "Total Revenue": format_currency(total_revenue),
        "Average Order Value": format_currency(average_order_value),
    }


def generate_category_breakdown(processed_transactions):
    """Groups sales volume and revenue performance by product category."""
    category_summary = {}

    for row in processed_transactions:
        category = row[2]
        quantity = row[3]
        revenue = row[5]

        if category not in category_summary:
            category_summary[category] = {"Units Sold": 0, "Revenue": 0.0}

        category_summary[category]["Units Sold"] += quantity
        category_summary[category]["Revenue"] += revenue

    return category_summary


def export_sales_report(processed_transactions, summary_metrics, category_data, target_directory="reports"):
    """Writes formatted summaries and itemized transactions into a structured CSV file."""
    if not os.path.exists(target_directory):
        os.makedirs(target_directory)

    today_str = datetime.now().strftime("%Y-%m-%d")
    file_path = os.path.join(target_directory, f"daily_sales_report_{today_str}.csv")

    with open(file_path, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)

        # Section 1: Daily Executive Summary
        writer.writerow(["--- DAILY EXECUTIVE SUMMARY ---"])
        writer.writerow(["Report Date", today_str])
        for key, val in summary_metrics.items():
            writer.writerow([key, val])
        writer.writerow([])

        # Section 2: Performance by Product Category
        writer.writerow(["--- PERFORMANCE BY PRODUCT CATEGORY ---"])
        writer.writerow(["Category", "Units Sold", "Total Revenue"])
        for category, stats in category_data.items():
            writer.writerow([category, stats["Units Sold"], format_currency(stats["Revenue"])])
        writer.writerow([])

        # Section 3: Itemized Transaction Log
        writer.writerow(["--- ITEMIZED ITEM TRANSACTION LOG ---"])
        writer.writerow(["Transaction ID", "Product Name", "Category", "Quantity Sold", "Unit Price", "Total Revenue"])
        for tx in processed_transactions:
            writer.writerow([
                tx[0],
                tx[1],
                tx[2],
                tx[3],
                format_currency(tx[4]),
                format_currency(tx[5]),
            ])

    print(f"Success! Automated Daily Sales Report compiled and saved to: '{file_path}'")
    return file_path


def main():
    input_csv = "raw_sales.csv"

    # Step 1: Ensure an input CSV exists (creates a starter file on the first run)
    create_sample_input_csv(input_csv)

    # Step 2: Read raw sales records from the external CSV
    raw_sales = load_sales_from_csv(input_csv)

    # Step 3: Validate, calculate totals, and generate metrics
    processed_tx = calculate_transaction_totals(raw_sales)
    summary_metrics = generate_aggregate_metrics(processed_tx)
    category_metrics = generate_category_breakdown(processed_tx)

    # Step 4: Export the formatted daily report
    export_sales_report(processed_tx, summary_metrics, category_metrics)


if __name__ == "__main__":
    main()
