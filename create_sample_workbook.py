from openpyxl import Workbook

workbook = Workbook()
sheet = workbook.active
sheet.title = "Supplier Comparison"

sheet.append(["Supplier Price Comparison"])
sheet.append(["Fictional data for portfolio demonstration"])
sheet.append([])

sheet.append([
    "Item", "Purchase history", "Stock quantity",
    "Quote 1", "Quote 2", "Quote 3", "Quote 4"
])

sheet.append([
    "Product A", 100, 50,
    "Supplier A\n$12/KG FOB",
    "Supplier B\n$10/KG FOB",
    "Supplier C\n$11/KG DAP",
    None
])

sheet.append([
    "Product B", 200, 75,
    "Supplier A\n$8/KG CIF",
    "Supplier B\n$7/KG CIF",
    "Supplier D\n9",
    None
])

sheet.append([
    "Product C", 150, 30,
    "Supplier B\n$20/KG DAP",
    "Supplier C\n$18/KG DAP",
    None,
    None
])

workbook.save("sample_supplier_quotes.xlsx")

print("Sample Excel workbook created successfully!")