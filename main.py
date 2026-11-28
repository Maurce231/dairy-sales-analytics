import csv

CHANNELS = ("Retail", "Wholesale")
STATUSES = ("Paid", "Receivable", "Waste")

CSV_FILE = "dairy_sales.csv"


def load_data():
    sales = []

    try:
        file = open(CSV_FILE, "r", encoding="utf-8")
    except FileNotFoundError:
        print("Could not find", CSV_FILE)
        return sales

    reader = csv.reader(file)
    next(reader)

    for row in reader:
        try:
            sale = {
                "date": row[0],
                "client": row[1],
                "channel": row[2],
                "product": row[3],
                "flavor": row[4],
                "size": row[5],
                "quantity": int(row[6]),
                "price": float(row[7]),
                "cost": float(row[8]),
                "status": row[9],
            }
        except (ValueError, IndexError):
            print("Skipping a bad row:", row)
            continue

        if sale["channel"] in CHANNELS and sale["status"] in STATUSES:
            sales.append(sale)

    file.close()
    return sales


def show_summary(sales):
    collected = 0
    owed = 0
    waste = 0
    paid_costs = 0

    clients = set()
    products = set()

    for sale in sales:
        clients.add(sale["client"])
        products.add(sale["product"])

        total_sale = sale["quantity"] * sale["price"]
        total_cost = sale["quantity"] * sale["cost"]

        if sale["status"] == "Paid":
            collected = collected + total_sale
            paid_costs = paid_costs + total_cost
        elif sale["status"] == "Receivable":
            owed = owed + total_sale
        else:
            waste = waste + total_cost

    profit = collected - paid_costs - waste

    print("\n--- FINANCIAL SUMMARY ---")
    print("Total records:", len(sales))
    print("Different clients:", len(clients))
    print("Products:", products)
    print("Money collected:", collected)
    print("Money owed (receivable):", owed)
    print("Loss from waste:", waste)
    print("Net profit:", profit)


def show_products(sales):
    units = {}
    income = {}
    costs = {}

    for sale in sales:
        if sale["status"] == "Waste":
            continue

        name = sale["product"]

        if name not in units:
            units[name] = 0
            income[name] = 0
            costs[name] = 0

        units[name] = units[name] + sale["quantity"]
        income[name] = income[name] + sale["quantity"] * sale["price"]
        costs[name] = costs[name] + sale["quantity"] * sale["cost"]

    print("\n--- RESULTS BY PRODUCT ---")
    for name in units:
        margin = income[name] - costs[name]
        print(name, "| units:", units[name], "| income:", income[name], "| margin:", margin)


def add_sale():
    print("\n--- ADD NEW RECORD ---")
    date = input("Date (YYYY-MM-DD): ")
    client = input("Client: ")
    channel = input("Channel (Retail / Wholesale): ")
    product = input("Product: ")
    flavor = input("Flavor: ")
    size = input("Size (like 250g, 1kg, 1L): ")
    status = input("Status (Paid / Receivable / Waste): ")

    if channel not in CHANNELS or status not in STATUSES:
        print("Invalid channel or status. Cancelled.")
        return

    try:
        quantity = int(input("Quantity: "))
        price = float(input("Unit price: "))
        cost = float(input("Unit cost: "))
    except ValueError:
        print("Quantity, price and cost must be numbers. Cancelled.")
        return

    file = open(CSV_FILE, "a", newline="", encoding="utf-8")
    writer = csv.writer(file)
    writer.writerow([date, client, channel, product, flavor, size, quantity, price, cost, status])
    file.close()
    print("Record saved.")


def make_charts(sales):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib is not installed. Use: pip install matplotlib")
        return

    income = {}
    for sale in sales:
        if sale["status"] != "Waste":
            name = sale["product"]
            if name not in income:
                income[name] = 0
            income[name] = income[name] + sale["quantity"] * sale["price"]

    plt.bar(income.keys(), income.values())
    plt.title("Income by Product")
    plt.ylabel("MXN")
    plt.savefig("dairy_report.png")
    plt.show()


def main():
    while True:
        sales = load_data()

        print("\n--- SALES SYSTEM ---")
        print("1. Financial summary")
        print("2. Results by product")
        print("3. Add new sale")
        print("4. Make chart")
        print("5. Exit")

        option = input("Choose an option: ")

        if option == "1":
            show_summary(sales)
        elif option == "2":
            show_products(sales)
        elif option == "3":
            add_sale()
        elif option == "4":
            make_charts(sales)
        elif option == "5":
            print("Bye!")
            break
        else:
            print("Invalid option.")


main()
