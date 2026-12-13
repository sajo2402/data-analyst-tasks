"""Load, analyze, and report on a small sales CSV dataset."""
import csv
from pathlib import Path

import numpy as np


# CSV fields are retained by category and numeric arrays are prepared for vector math.
def load_data(path):
    """Load valid sales rows and return text columns plus NumPy numeric arrays."""
    months = []
    regions = []
    products = []
    units = []
    prices = []
    skipped_rows = 0

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    month = (row.get("month") or "").strip()
                    region = (row.get("region") or "").strip()
                    product = (row.get("product") or "").strip()
                    sale_units = int(row.get("units"))
                    sale_price = float(row.get("price"))
                    if not month or not region or not product or sale_units < 0 or sale_price < 0:
                        raise ValueError("Missing or negative sales data")
                except (KeyError, TypeError, ValueError):
                    skipped_rows += 1
                    continue
                months.append(month)
                regions.append(region)
                products.append(product)
                units.append(sale_units)
                prices.append(sale_price)
    except FileNotFoundError:
        print(f"File not found: {path}")
        return {
            "months": [],
            "regions": [],
            "products": [],
            "units": np.array([], dtype=int),
            "prices": np.array([], dtype=float),
            "skipped_rows": 0,
            "missing_file": True,
        }

    return {
        "months": months,
        "regions": regions,
        "products": products,
        "units": np.array(units, dtype=int),
        "prices": np.array(prices, dtype=float),
        "skipped_rows": skipped_rows,
        "missing_file": False,
    }


def analyze(data):
    """Calculate revenue and summary statistics using NumPy vector operations."""
    units = data["units"]
    prices = data["prices"]
    revenues = units * prices

    if units.size == 0:
        return {
            "sale_count": 0,
            "skipped_rows": data["skipped_rows"],
            "total_revenue": 0.0,
            "best_month": "N/A",
            "best_region": "N/A",
            "top_product": "N/A",
            "average_revenue_per_sale": 0.0,
            "revenue_std": 0.0,
            "missing_file": data["missing_file"],
        }

    month_names = np.array(data["months"])
    unique_months = np.unique(month_names)
    month_revenues = np.array(
        [revenues[month_names == month].sum() for month in unique_months]
    )
    best_month = str(unique_months[int(month_revenues.argmax())])

    region_names = np.array(data["regions"])
    unique_regions = np.unique(region_names)
    region_revenues = np.array(
        [revenues[region_names == region].sum() for region in unique_regions]
    )
    best_region = str(unique_regions[int(region_revenues.argmax())])

    product_names = np.array(data["products"])
    unique_products = np.unique(product_names)
    product_units = np.array(
        [units[product_names == product].sum() for product in unique_products]
    )
    top_product = str(unique_products[int(product_units.argmax())])

    return {
        "sale_count": int(units.size),
        "skipped_rows": data["skipped_rows"],
        "total_revenue": float(revenues.sum()),
        "best_month": best_month,
        "best_region": best_region,
        "top_product": top_product,
        "average_revenue_per_sale": float(revenues.mean()),
        "revenue_std": float(revenues.std()),
        "missing_file": data["missing_file"],
    }


def save_report(results, path):
    """Write the analysis summary in a readable plain-text format."""
    lines = [
        "Sales Data Analysis Report",
        "==========================",
        f"Valid sales: {results['sale_count']}",
        f"Bad rows skipped: {results['skipped_rows']}",
        f"Total revenue: ${results['total_revenue']:,.2f}",
        f"Best month by revenue: {results['best_month']}",
        f"Best region by revenue: {results['best_region']}",
        f"Product with highest units sold: {results['top_product']}",
        f"Average revenue per sale: ${results['average_revenue_per_sale']:,.2f}",
        f"Revenue standard deviation: ${results['revenue_std']:,.2f}",
    ]
    if results["missing_file"]:
        lines.insert(2, "No data was available because the input file was missing.")
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    """Run the capstone analysis using the bundled sales data."""
    data = load_data(Path(__file__).with_name("sales.csv"))
    results = analyze(data)
    report_path = Path(__file__).with_name("report.txt")
    save_report(results, report_path)
    print(f"Report saved to {report_path}")
    print(f"Bad rows skipped: {results['skipped_rows']}")
    print(f"Total revenue: ${results['total_revenue']:,.2f}")


if __name__ == "__main__":
    main()
