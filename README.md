# Supplier Quotation Analysis & Automation

A Python-based data processing project that automates supplier
quotation extraction, data cleaning, price ranking, and CSV
report generation from Excel spreadsheets.

## Business Problem

Supplier quotations are often recorded in inconsistent formats,
making manual price comparison time-consuming and difficult.

This project demonstrates how Python can transform unstructured
quotation data into organized and actionable reports.

## Features

- Extract supplier quotations from Excel workbooks
- Clean unstructured data using regular expressions
- Identify missing and incomplete quotations
- Convert quoted prices into numeric values
- Group quotations by product
- Rank extracted prices in ascending order
- Generate structured CSV reports
- Generate fictional Excel datasets for demonstration

## Technologies Used

- Python
- Openpyxl
- Regular Expressions (Regex)
- CSV
- Microsoft Excel
- GitHub

## Data Processing Workflow

Excel Input
    -> Data Extraction
    -> Data Cleaning
    -> Data Validation
    -> Product Grouping
    -> Price Ranking
    -> CSV Report Generation

## Installation

Install the required dependencies:

```bash
py -m pip install -r requirements.txt
```

## How to Run

Generate the sample Excel workbook:

```bash
py create_sample_workbook.py
```

Run the analysis:

```bash
py excel_analysis.py
```

On systems without the Windows Python launcher, use python
instead of py.

## Sample Results

| Metric | Result |
|---|---:|
| Total quotation cells | 12 |
| Prices extracted | 7 |
| Quotations requiring review | 1 |
| Missing quotations | 4 |
| Products analyzed | 3 |

## Lowest Quoted Prices

| Product | Supplier | Price/kg |
|---|---|---:|
| Product A | Supplier B | $10.00 |
| Product B | Supplier B | $7.00 |
| Product C | Supplier C | $18.00 |

## Generated Report

The program creates sample_analysis_report.csv inside the
supplier_analysis_private folder in the user's home directory.

The report includes product names, quote positions, suppliers,
numeric prices, original quotations, and review status.

## Limitations

The program currently recognizes dollar-denominated quotations
with an explicit per-kilogram unit.

Incomplete quotations are excluded from ranking and flagged
through the data cleaning summary.

Rankings represent quoted prices, not verified landed costs.
Shipping terms, currency, product specifications, and other
procurement costs require additional validation.

## Data Privacy

All data included in this public repository is fictional.
No confidential company data is included.

## Future Improvements

- SQL database integration
- Landed cost calculation
- Interactive analytics dashboard
- Automated data validation tests
- API integration

## Author

Ganesh Reddy Gunta