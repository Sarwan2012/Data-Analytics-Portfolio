# Restaurant Sales & Performance Analytics

**Portfolio project | Excel + SQL + Python + Power BI**

## Business objective
Analyze restaurant order data to understand sales performance, popular menu categories, payment preferences, branch performance, ordering hours, and customer ratings.

## Dataset
This project contains 1,200 synthetic order records for a fictional restaurant group with three branches. The data is generated for portfolio practice and does not represent a real business or customer.

## Tools
- Excel: data review, cleaning workbook, summaries
- SQL (MySQL 8+): business queries
- Python: pandas, NumPy, Matplotlib, Seaborn
- Power BI: interactive dashboard (build using the included guide)

## Repository structure
- `Dataset/`: raw CSV and Excel source data
- `Excel/`: workbook with raw, cleaned, and summary sheets
- `SQL/`: SQL analysis queries
- `Python/`: Jupyter notebook and Python script
- `PowerBI/`: cleaned Power BI import file and dashboard guide
- `Screenshots/`: add dashboard screenshots after building the report

## How to run
1. Install Python packages: `pip install pandas numpy matplotlib seaborn openpyxl jupyter`
2. Open `Python/restaurant_analysis.ipynb` in Jupyter.
3. Run cells from top to bottom. If running from another folder, adjust the CSV path.
4. Open `Excel/restaurant_analysis.xlsx` in Excel.
5. Import `Dataset/restaurant_orders_raw.csv` into MySQL as `restaurant_orders`, then run `SQL/restaurant_analysis.sql`.
6. Follow `PowerBI/POWER_BI_GUIDE.md` to build and save the Power BI report.

## Important note
The dataset is synthetic and intended for demonstration. Revenue and profit figures are illustrative estimates, not verified financial statements.
