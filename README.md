# Retail Sales Analytics and Data Engineering Project

## Project Overview

This project demonstrates an end-to-end Retail Data Engineering and Business Intelligence workflow using Python, Pandas, Excel, Jupyter Notebook, and Power BI.

The objective of this project is to transform raw retail transaction data into a clean, analytics-ready dataset and build an interactive Power BI dashboard for business analysis and reporting.

The project covers:

- Data ingestion
- Data cleaning
- Missing value handling
- Duplicate removal
- Data standardization
- Data validation
- Privacy masking
- Feature engineering
- Revenue analysis
- Dashboard creation using Power BI

---

# Dashboard Preview

### 1. Revenue Analysis Dashboard

This dashboard provides a high-level overview of retail business performance using key KPIs such as Total Revenue, Total Orders, Total Quantity Sold, and Average Order Value.  
It also includes revenue analysis by category, city, payment method, and monthly sales trends to help identify overall business growth patterns.

![Revenue Analysis](Screenshots/revenue_analysis_dashboard.png)

---

### 2. Product Performance Dashboard

This dashboard focuses on analyzing product-level performance across the retail business.  
It highlights top-performing products based on revenue and quantity sold, along with detailed tabular insights for better product comparison and business decision-making.

![Product Performance](Screenshots/product_performance_dashboard.png)

---

### 3. Category Trends Dashboard

This dashboard analyzes category-wise sales trends and customer purchasing behavior.  
It provides insights into revenue contribution and quantity distribution across different product categories, helping identify the most profitable categories and seasonal trends.

![Category Trends](Screenshots/category_trends_dashboard.png)

---

### 4. Regional Insights Dashboard

This dashboard provides city-wise and region-wise business insights.  
It helps analyze revenue distribution, transaction trends, and monthly performance across different locations, enabling better regional business analysis and strategy planning.

![Regional Insights](Screenshots/regional_insights_dashboard.png)

---

# Business Problem

Retail data collected from multiple systems often contains:

- Missing values
- Duplicate records
- Inconsistent categories
- Invalid transactions
- Privacy-sensitive customer information

This project solves these issues by building a complete data engineering pipeline and transforming raw data into meaningful business insights.

---

# Technology Stack

## Programming & Data Processing

- Python
- Pandas
- NumPy
- Jupyter Notebook

## Visualization

- Power BI

## Data Source

- Excel (.xlsx)

---

# Project Workflow

## 1. Data Ingestion

Retail datasets were loaded from Excel sheets into Pandas DataFrames.

### Input Sheets

- product_details
- retail_data1
- retail_data2

---

## 2. Data Merging

Multiple retail datasets were merged into a unified dataset.

### Techniques Used

- `pd.concat()`
- Dataset consolidation

---

## 3. Missing Value Analysis

Missing values across all columns were identified and analyzed.

### Activities

- Null value detection
- Missing value reporting
- Data quality checks

---

## 4. Duplicate Record Removal

Duplicate records were identified and removed to improve data integrity.

### Techniques Used

- `drop_duplicates()`

---

## 5. Data Standardization

Inconsistent categorical values were standardized.

### Examples

- ELEC → Electronics
- FURN → Furniture
- home appliances → Home Appliances
- CLOTH → Clothing

### Activities

- Text normalization
- Category mapping
- Formatting corrections

---

## 6. Date Transformation

Transaction dates were converted into standard datetime format.

### Techniques Used

- `pd.to_datetime()`

---

## 7. Data Validation

Invalid transactions were identified and removed.

### Validation Rules

- Quantity must be greater than zero
- Invalid records removed

---

## 8. Data Privacy & Security

Sensitive customer information was protected using masking and hashing techniques.

### Activities

- Email masking
- Phone number hashing
- PII protection

---

## 9. Feature Engineering

Additional business-related analytical columns were created.

### Features Created

- Revenue
- Month
- Final Product Name
- Final Category

---

## 10. Power BI Dashboard Development

An interactive Power BI dashboard was created for business reporting and analytics.

### Dashboard Features

- KPI Cards
- Revenue Analysis
- Category-wise Sales Analysis
- City-wise Revenue Analysis
- Monthly Revenue Trends
- Payment Method Analysis
- Interactive Filters & Slicers

---

# Key Business Insights

- Electronics generated the highest revenue contribution
- Revenue trends varied across months
- Payment methods showed balanced usage distribution
- Major cities contributed significantly to total sales revenue

---

# Dashboard KPIs

- Total Revenue
- Total Orders
- Total Quantity Sold
- Average Order Value

---

# Project Structure

```bash

Retail-Data-Engineering-Project/
│
├── README.md
├── Requirements.txt
│
├── code/
│   ├── retail_pipeline.ipynb
│   └── retail_pipeline.py
│
├── Data/
│   ├── raw/
│   │   └── USECASE - Data Engineering.xlsx
│   │
│   └── processed/
│       └── final_retail_dataset.xlsx
│
├── PowerBI/
│   └── power_bi_dashboard.pbix
│
├── Screenshots/
│   ├── revenue_analysis_dashboard.png
│   ├── product_performance_dashboard.png
│   ├── category_trends_dashboard.png
│   └── regional_insights_dashboard.png
│
└── Documentation/
    ├── Retail_Sales_Analytics_Documentation.docx
    ├── architecture_diagram.png
    ├── data_flow_diagram.png
    └── data_model_diagram.png
```

---

# How to Run the Project

## 1. Clone the Repository

```bash
git clone <repository-link>
```

---

## 2. Install Dependencies

```bash
pip install pandas numpy openpyxl
```

---

## 3. Run Jupyter Notebook

```bash
jupyter notebook
```

Open:

```bash
code/retail_pipeline.ipynb
```

---

## 4. Open Power BI Dashboard

Open:

```bash
PowerBI/power_bi_dashboard.pbix
```

using Power BI Desktop.

---

# Future Enhancements

- Cloud integration using Azure or AWS
- SQL data warehouse integration
- Real-time streaming pipelines
- Automated ETL scheduling
- Advanced Power BI analytics
- Machine learning-based sales forecasting

---

# Skills Demonstrated

## Data Engineering

- ETL Pipeline Development
- Data Cleaning
- Data Transformation
- Data Validation
- Feature Engineering

## Data Analytics

- KPI Analysis
- Business Intelligence
- Dashboard Development
- Trend Analysis

## Tools & Technologies

- Python
- Pandas
- Power BI
- Excel
- Jupyter Notebook

---

# Conclusion

This project demonstrates the complete lifecycle of transforming raw retail transaction data into a business-ready analytics solution using modern data engineering and visualization techniques.

The project highlights practical implementation of:

- ETL processing
- Data quality management
- Privacy protection
- Feature engineering
- Business intelligence dashboarding
