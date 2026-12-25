import re
from openpyxl import load_workbook

workbook = load_workbook("sample_supplier_quotes.xlsx")
sheet = workbook["Supplier Comparison"]

valid = 0
review = 0
missing = 0
cleaned_data = []

for row in sheet.iter_rows(min_row=5, values_only=True):
    item = row[0]

    if not item:
        continue

    quotes = row[3:7]

    for quote in quotes:

        if quote is None:
            missing += 1
            continue

        match = re.search(
            r"\$\s*(\d+(?:\.\d+)?)\s*/\s*kg\b",
            str(quote),
            re.IGNORECASE
        )
        if match:
             price = float(match.group(1))

             cleaned_data.append({
                 "item": item,
                 "supplier": str(quote).splitlines()[0].strip(),
                 "price_per_kg": price,
                 "original_quote": str(quote)
                })
             valid += 1
        else:
            review += 1

print("DATA CLEANING REPORT")
print("Prices extracted:", valid)
print("Needs manual review:", review)
print("Missing quotations:", missing)
print("Structured records:", len(cleaned_data))

grouped_items = {}

for record in cleaned_data:
    item = record["item"]

    if item not in grouped_items:
        grouped_items[item] = []

    grouped_items[item].append(record)

print("Products with extracted prices:", len(grouped_items))

print("\nSUPPLIER PRICE RANKING")

for item, records in grouped_items.items():

    ranked = sorted(
        records,
        key=lambda record: record["price_per_kg"]
    )

    print("\nProduct:", item)

    for position, record in enumerate(ranked, start=1):
        print(
            position,
            record["supplier"],
            f"${record['price_per_kg']:.2f}/kg"
        )

    print("Lowest quoted price:", ranked[0]["supplier"])
    print("Verify shipping terms and specifications.")
    import csv
from pathlib import Path

output_folder = Path.home() / "supplier_analysis_private"
output_folder.mkdir(exist_ok=True)

output_file = output_folder /"sample_analysis_report.csv"

with output_file.open("w", newline="", encoding="utf-8-sig") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Product",
        "Quote Position",
        "Supplier",
        "Price per KG",
        "Original Quote",
        "Review Status"
    ])

    for item, records in grouped_items.items():

        ranked = sorted(
            records,
            key=lambda record: record["price_per_kg"]
        )

        for position, record in enumerate(ranked, start=1):

            writer.writerow([
                item,
                position,
                record["supplier"],
                record["price_per_kg"],
                record["original_quote"],
                "Verify delivery terms and specifications"
            ])

print("\nReport generated successfully!")
print("Location:", output_file)