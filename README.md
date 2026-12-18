# Automated Daily Sales Reporter

A lightweight Python automation script that reads raw daily sales transactions from a CSV file, validates the data, computes key performance metrics, and exports a structured, multi-section daily sales report.


## Features

- **Zero External Dependencies:** Built exclusively using Python's built-in standard libraries (`os`, `csv`, and `datetime`).
- **Automatic Sample Generation:** Automatically creates a starter `raw_sales.csv` input file if one is not found on the first run.
- **Data Validation & Cleaning:** Skips blank lines, malformed rows, negative quantities/prices, and invalid numeric entries with helpful console warnings.
- **KPI & Category Analytics:** Calculates Total Orders, Total Revenue, Average Order Value (AOV), and breaks down units sold and revenue by product category.
- **Universal Spreadsheet Compatibility:** Uses standard ASCII currency formatting (`Rs. 1,250.00`) to prevent encoding or formula errors when opened in Excel or Google Sheets.
- **Dated Report Export:** Automatically creates a `reports/` directory and saves reports with the current date (`daily_sales_report_YYYY-MM-DD.csv`).

---

## Project Structure

```text
Automated_Daily_Sales_Reporter/
├── sales_reporter.py                         # Main Python script
├── raw_sales.csv                             # Input CSV containing raw sales transactions
├── reports/
│   └── daily_sales_report_YYYY-MM-DD.csv     # Generated daily output report
└── README.md                                 # Project documentation
```

---

## Prerequisites

- **Python 3.6 or higher** installed on your system.
- No `pip` installations or third-party packages are required.

---

## How to Use

1. **Clone or download** this repository to your local machine:
   ```bash
   git clone https://github.com
   cd Automated_Daily_Sales_Reporter
   ```

2. **Prepare your input data (Optional):**
   - Place your sales data in a file named `raw_sales.csv` in the root directory using the following format:
     ```csv
     Transaction ID,Product Name,Category,Quantity,Unit Price
     1001,Wireless Mouse,Electronics,5,25.00
     1002,Office Chair,Furniture,2,150.00
     ```
   - *Note:* If `raw_sales.csv` does not exist, the script will automatically generate a sample file for you.

3. **Run the script:**
   ```bash
   python sales_reporter.py
   ```

4. **View your report:**
   - Open the newly generated CSV file inside the `reports/` folder (e.g., `reports/daily_sales_report_2026-11-14.csv`).

---

## Sample Output

When executed with the default sample data, the generated CSV report is organized into three clear sections:

```csv
--- DAILY EXECUTIVE SUMMARY ---
Report Date,2026-11-14
Total Orders,6
Total Revenue,"Rs. 1,002.00"
Average Order Value,"Rs. 167.00"

--- PERFORMANCE BY PRODUCT CATEGORY ---
Category,Units Sold,Total Revenue
Electronics,9,"Rs. 410.00"
Furniture,6,"Rs. 442.00"
Lifestyle,10,"Rs. 150.00"

--- ITEMIZED ITEM TRANSACTION LOG ---
Transaction ID,Product Name,Category,Quantity Sold,Unit Price,Total Revenue
1001,Wireless Mouse,Electronics,5,"Rs. 25.00","Rs. 125.00"
1002,Office Chair,Furniture,2,"Rs. 150.00","Rs. 300.00"
1003,Mechanical Keyboard,Electronics,3,"Rs. 80.00","Rs. 240.00"
1004,Desk Lamp,Furniture,4,"Rs. 35.50","Rs. 142.00"
1005,Water Bottle,Lifestyle,10,"Rs. 15.00","Rs. 150.00"
1006,Bluetooth Speaker,Electronics,1,"Rs. 45.00","Rs. 45.00"
```
---
