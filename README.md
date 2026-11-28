# Dairy Sales & Cash Flow Analytics System

A two-tier operational tracking and financial auditing solution built to transition a local dairy producer from manual paper remissions to structured, data-driven decision-making.

## Business Problem & Architecture
Manual paper records made it difficult to distinguish real cash flow from invoiced accounts receivable and raw material costs. This system solves the bottleneck through two layers:

1. **Operational Layer (Google Sheets):** Structured daily capture interface with data validation rules, automated pricing lookups (`SUMIFS`), and real-time tracking of paid orders vs. pending wholesale invoices.
2. **Analytical Layer (Python CLI):** Command-line auditing tool (`main.py`) that parses transaction logs (`dairy_sales.csv`), filters invalid entries, calculates unit margins and waste losses, and generates visual revenue reports.

## Key Features
* **Cash Flow vs. Receivables Separation:** Isolates actual collected cash (`Paid`) from wholesale credit (`Receivable`) and production losses (`Waste`).
* **Product-Level Margin Auditing:** Aggregates units sold, gross revenue, and net profit per product line (*Panela Cheese, Jocoque, Requeson, Yogurt, Whole Milk*).
* **Automated Visualization:** Exports a bar chart (`dairy_report.png`) comparing net revenue across product categories using `matplotlib`.

## Sample Output
![Income by Product](dairy_report.png)

## How to Run
1. Clone the repository and ensure Python 3.x is installed.
2. Install the visualization dependency:
   ```bash
   pip install matplotlib