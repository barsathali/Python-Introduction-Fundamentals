"""Sales Analytics and SQL Reconciliation using collections and grouping."""
from collections import Counter, defaultdict
from statistics import mean
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = BASE_DIR / "src"
REPORT_FILE = SRC_DIR / "reconciliation_report.txt"

customers = [
    {"customer_id": 1, "customer_name": "Arun", "city": "Chennai"},
    {"customer_id": 2, "customer_name": "Priya", "city": "Madurai"},
    {"customer_id": 3, "customer_name": "Kumar", "city": "Chennai"},
    {"customer_id": 4, "customer_name": "Divya", "city": "Salem"},
    {"customer_id": 5, "customer_name": "Ravi", "city": "Madurai"},
]

products = [
    {"product_id": 101, "product_name": "Laptop", "category": "Electronics"},
    {"product_id": 102, "product_name": "Mouse", "category": "Electronics"},
    {"product_id": 103, "product_name": "Keyboard", "category": "Electronics"},
    {"product_id": 104, "product_name": "Chair", "category": "Furniture"},
    {"product_id": 105, "product_name": "Table", "category": "Furniture"},
]

orders = [
    {"order_id": 1001, "customer_id": 1, "order_date": "2026-11-01"},
    {"order_id": 1002, "customer_id": 1, "order_date": "2026-12-01"},
    {"order_id": 1003, "customer_id": 3, "order_date": "2026-11-05"},
    {"order_id": 1004, "customer_id": 3, "order_date": "2026-12-05"},
    {"order_id": 1005, "customer_id": 2, "order_date": "2026-11-10"},
    {"order_id": 1006, "customer_id": 2, "order_date": "2026-12-10"},
    {"order_id": 1007, "customer_id": 4, "order_date": "2026-11-15"},
    {"order_id": 1008, "customer_id": 4, "order_date": "2026-11-20"},
]

order_items = [
    {"item_id": 1, "order_id": 1001, "product_id": 101, "quantity": 1, "unit_price": 50000},
    {"item_id": 2, "order_id": 1002, "product_id": 102, "quantity": 11, "unit_price": 500},
    {"item_id": 3, "order_id": 1003, "product_id": 101, "quantity": 1, "unit_price": 50000},
    {"item_id": 4, "order_id": 1004, "product_id": 103, "quantity": 3, "unit_price": 500},
    {"item_id": 5, "order_id": 1005, "product_id": 105, "quantity": 1, "unit_price": 8500},
    {"item_id": 6, "order_id": 1006, "product_id": 104, "quantity": 1, "unit_price": 4500},
    {"item_id": 7, "order_id": 1007, "product_id": 105, "quantity": 1, "unit_price": 6000},
    {"item_id": 8, "order_id": 1008, "product_id": 104, "quantity": 1, "unit_price": 4000},
]


class DataQualityError(Exception):
    """Raised when a sales item contains invalid source data."""


def validate_price(item):
    if item["unit_price"] is None:
        raise DataQualityError(f"Missing price in item {item['item_id']}")
    if item["unit_price"] < 0:
        raise DataQualityError(f"Negative price in item {item['item_id']}")
    if item["quantity"] <= 0:
        raise DataQualityError(f"Invalid quantity in item {item['item_id']}")


def build_sales_records():
    customer_lookup = {item["customer_id"]: item for item in customers}
    product_lookup = {item["product_id"]: item for item in products}
    order_lookup = {item["order_id"]: item for item in orders}

    test_items = order_items + [
        {"item_id": 9, "order_id": 1001, "product_id": 102, "quantity": 1, "unit_price": None},
        {"item_id": 10, "order_id": 1001, "product_id": 102, "quantity": 1, "unit_price": -10},
    ]

    sales_records = []
    invalid_records = []
    for item in test_items:
        try:
            validate_price(item)
            order = order_lookup[item["order_id"]]
            customer = customer_lookup[order["customer_id"]]
            product = product_lookup[item["product_id"]]
            sales_records.append({
                "order_id": order["order_id"],
                "customer_id": customer["customer_id"],
                "customer_name": customer["customer_name"],
                "city": customer["city"],
                "order_date": order["order_date"],
                "product_name": product["product_name"],
                "category": product["category"],
                "quantity": item["quantity"],
                "unit_price": item["unit_price"],
                "revenue": item["quantity"] * item["unit_price"],
            })
        except DataQualityError as error:
            invalid_records.append(str(error))
            print(f"Data quality error: {error}")
    return sales_records, invalid_records


def revenue_per_category(records):
    revenue = Counter()
    for record in records:
        revenue[record["category"]] += record["revenue"]
    return dict(revenue)


def top_n_customers(records, n=3):
    spending = Counter()
    for record in records:
        spending[record["customer_name"]] += record["revenue"]
    return spending.most_common(n)


def partition_orders(records, threshold=10000):
    totals = defaultdict(int)
    for record in records:
        totals[record["order_id"]] += record["revenue"]
    high = {order: total for order, total in totals.items() if total >= threshold}
    low = {order: total for order, total in totals.items() if total < threshold}
    return high, low


def month_wise_sales(records):
    sorted_records = sorted(records, key=lambda item: item["order_date"][:7])
    return {
        month: sum(item["revenue"] for item in group)
        for month, group in __import__("itertools").groupby(
            sorted_records, key=lambda item: item["order_date"][:7]
        )
    }


def find_repeat_customers(records):
    customer_orders = defaultdict(set)
    for record in records:
        customer_orders[record["customer_name"]].add(record["order_id"])
    return {
        name: len(order_ids)
        for name, order_ids in customer_orders.items()
        if len(order_ids) > 1
    }


def average_basket_value(records):
    order_totals = defaultdict(int)
    for record in records:
        order_totals[record["order_id"]] += record["revenue"]
    return mean(order_totals.values()) if order_totals else 0


def main():
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    sales_records, invalid_records = build_sales_records()

    print("\nTASK 1: SALES ANALYTICS")
    category_revenue = revenue_per_category(sales_records)
    top_customers = top_n_customers(sales_records)
    high_orders, low_orders = partition_orders(sales_records)
    monthly_sales = month_wise_sales(sales_records)
    repeat_customers = find_repeat_customers(sales_records)
    basket_average = average_basket_value(sales_records)

    print("Revenue per category:", category_revenue)
    print("Top 3 customers:", top_customers)
    print("High-value orders:", high_orders)
    print("Low-value orders:", low_orders)
    print("Month-wise sales:", monthly_sales)
    print("Repeat customers:", repeat_customers)
    print("Average basket value:", round(basket_average, 2))

    print("\nTASK 2: AVERAGE ORDER VALUE")
    order_totals = defaultdict(int)
    for record in sales_records:
        order_totals[record["order_id"]] += record["revenue"]
    print("Mean order value:", round(mean(order_totals.values()), 2))

    city_to_region = {
        "Chennai": "North Tamil Nadu",
        "Madurai": "South Tamil Nadu",
        "Salem": "West Tamil Nadu",
    }
    region_cities = defaultdict(lambda: defaultdict(set))
    for record in sales_records:
        region = city_to_region[record["city"]]
        region_cities[region][record["city"]].add(record["order_id"])
    region_summary = {
        region: {city: len(order_ids) for city, order_ids in cities.items()}
        for region, cities in region_cities.items()
    }
    print("Region -> City -> Order count:", region_summary)

    print("\nTASK 3: PYTHON VERSUS SQL RECONCILIATION")
    sql_category_revenue = {"Electronics": 107000, "Furniture": 23000}
    sql_monthly_sales = {"2026-11": 118500, "2026-12": 11500}
    sql_customer_spending = {
        "Arun": 55500, "Kumar": 51500, "Priya": 13000, "Divya": 10000
    }
    python_customer_spending = dict(Counter({
        name: sum(record["revenue"] for record in sales_records
                  if record["customer_name"] == name)
        for name in {record["customer_name"] for record in sales_records}
    }))

    comparisons = [
        ("Category Revenue", category_revenue, sql_category_revenue),
        ("Monthly Sales", monthly_sales, sql_monthly_sales),
        ("Customer Spending", python_customer_spending, sql_customer_spending),
    ]

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        for report, python_result, sql_result in comparisons:
            status = "MATCH" if python_result == sql_result else "DIFFERENCE"
            print(f"\n{report}")
            print("Python:", python_result)
            print("SQL:", sql_result)
            print("Status:", status)
            file.write(
                f"{report}\nPython: {python_result}\nSQL: {sql_result}\n"
                f"Status: {status}\n\n"
            )

    print("\nTASK 4: RECONCILIATION")
    print(f"Valid records: {len(sales_records)}")
    print(f"Rejected records: {len(invalid_records)}")
    print("Report saved to:", REPORT_FILE.name)

    print("\nTASK 5: LOOP VERSUS COMPREHENSION")
    high_value_comprehension = [
        record for record in sales_records if record["revenue"] >= 10000
    ]
    high_value_loop = []
    for record in sales_records:
        if record["revenue"] >= 10000:
            high_value_loop.append(record)

    print("Comprehension count:", len(high_value_comprehension))
    print("Loop count:", len(high_value_loop))
    print("Both results match:", high_value_comprehension == high_value_loop)
    print("Invalid records:", len(invalid_records))
    print("Rejected records:", len(invalid_records))
    print("All tasks completed.")


if __name__ == "__main__":
    main()
