# Adventure Works sales and customer analytics

**SQL Server · Power BI · DAX**

A single order can contain several products. This project separates sales lines from distinct orders to answer three questions. How much did customers spend per order? How much gross profit remained after product costs? Which products actually sold?

![Executive sales dashboard](PowerBI/dashboards/Executive_Sales_Analysis.png)

[Power BI workbook](PowerBI/dashboards/SALES_DASHBOARD.pbix) · [SQL scripts](scripts) · [Source tables](datasets/raw_data) · [Project roadmap](docs/project_roadmap.png)

## Results from the checked-in CSV files

| Measure | Result | Method |
|---|---:|---|
| Sales | $29,356,250 | Sum sales amount over 60,398 lines |
| Orders | 27,659 | Count distinct order numbers |
| Average order value | $1,061.36 | Sales divided by distinct orders |
| Customers with sales | 18,484 | Distinct customer keys on sales lines |
| Estimated gross profit | $11,685,757 | Sales less quantity × catalog cost per line |
| Gross margin | 39.81% | Gross profit divided by sales |

**Scope matters.** The product dashboard image shows 271 products. The CSV snapshot has 295 catalog keys and 130 keys with sales. Treat the dashboard product count as unreconciled until its filters and model snapshot are checked. The estimates above use all rows, including 19 with missing order dates. The customer and product reporting scripts can exclude undated lines.

## Explore the analysis

| Customer behavior | Product economics |
|---|---|
| [![Customer dashboard](PowerBI/dashboards/Customer_Analysis_Dashboard.png)](PowerBI/dashboards/Customer_Analysis_Dashboard.png) | [![Product dashboard](PowerBI/dashboards/Product_Performance_Analysis.png)](PowerBI/dashboards/Product_Performance_Analysis.png) |
| [Customer report](scripts/12_report_customers.sql) groups spending and order frequency by customer. Recency uses the current date, so it changes as the sample ages. | [Product report](scripts/13_report_products.sql) groups sales and customers by product. Compare volume with margin before prioritizing a category. |

Start with [ranking](scripts/06_ranking_analysis.sql), then examine [monthly trends](scripts/07_change_over_time_analysis.sql), [cumulative sales](scripts/08_cumulative_analysis.sql) and [share of total](scripts/11_part_to_whole_analysis.sql). The star schema joins fact_sales to dim_products and dim_customers using their respective keys.

## Reproduce the analysis

- **No database required.** Run `python verify.py` from this directory with Python 3 to verify keys, dates, totals and product coverage.
- **Power BI Desktop.** Download the PBIX and open it locally. Check data source settings before refreshing. Compare the cleared report with the CSV checks above.
- **SQL Server.** Use a disposable instance. [Initialization](scripts/00_init_database.sql) drops an existing DataWarehouseAnalytics database. Review it first. Put the checkout at `C:\sql\SQL_Data_Analytics_Project` on the SQL Server host or change the three import paths. The SQL Server service needs read access. Run 00 once, select DataWarehouseAnalytics, then run 01 through 13 in order. [Reconcile](scripts/14_reconcile.sql) against the table above.

## Measure logic

```dax
Total Sales = SUM(fact_sales[sales_amount])
Total Orders = DISTINCTCOUNT(fact_sales[order_number])
Average Order Value = DIVIDE([Total Sales], [Total Orders])
Total Product Cost = SUMX(fact_sales, fact_sales[quantity] * RELATED(dim_products[cost]))
Gross Profit = [Total Sales] - [Total Product Cost]
Gross Margin = DIVIDE([Gross Profit], [Total Sales])
```

These equivalents assume an active many-to-one product relationship. Cost uses the catalog snapshot and excludes operating expenses. See the [warehouse project](https://github.com/kiran5814/SQL_Data_Warehouse_Project) for the upstream modeling approach.


---

**Katta Satya Chandra Kiran** · [Portfolio](https://kiran5814.github.io/) · [LinkedIn](https://www.linkedin.com/in/satya-chandra-kiran-katta-b49a84286)
