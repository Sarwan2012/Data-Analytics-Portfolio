# Power BI Dashboard Guide

1. Open Power BI Desktop.
2. Select **Get data > Text/CSV** and import `restaurant_orders_cleaned.csv`.
3. Confirm `Order_Date` is Date and numeric fields are numeric.
4. Create these measures:

```DAX
Total Revenue = CALCULATE(SUM(restaurant_orders_cleaned[Net_Sales_PKR]), restaurant_orders_cleaned[Order_Status] = "Completed")

Completed Order Lines = CALCULATE(COUNTROWS(restaurant_orders_cleaned), restaurant_orders_cleaned[Order_Status] = "Completed")

Estimated Profit = CALCULATE(SUM(restaurant_orders_cleaned[Profit_Estimate_PKR]), restaurant_orders_cleaned[Order_Status] = "Completed")

Average Rating = AVERAGE(restaurant_orders_cleaned[Customer_Rating])
```

5. Suggested visuals:
   - Cards: Total Revenue, Completed Order Lines, Estimated Profit, Average Rating
   - Line chart: Order_Date (Month) vs Net_Sales_PKR
   - Bar chart: Category vs Net_Sales_PKR
   - Donut chart: Payment_Method vs Order count
   - Column chart: Branch vs Net_Sales_PKR
   - Column chart: Order_Hour vs Order count
6. Add slicers for Branch, Order_Type, and Order_Date.
7. Save your report as `restaurant_dashboard.pbix` in this folder.

Note: The PBIX file is not pre-generated; create it in Power BI Desktop using this guide and the included cleaned CSV.
