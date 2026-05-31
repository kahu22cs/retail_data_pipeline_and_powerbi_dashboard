#!/usr/bin/env python
# coding: utf-8

# # Retail Sales Data Processing and Business Insights Generation
# 
# ## End-to-End Data Engineering Pipeline Project
# 
# ### Objective
# This project focuses on building a complete retail data engineering pipeline for ABC Retail Solutions. The pipeline performs data ingestion, data cleaning, transformation, PII masking, KPI generation, and business intelligence reporting using Power BI.
# 
# ### Technologies Used
# - Python
# - Pandas
# - NumPy
# - Jupyter Notebook
# - Power BI
# 
# ### Business Goals
# - Improve data quality
# - Generate accurate business insights
# - Standardize retail transaction data
# - Protect sensitive customer information
# - Enable interactive reporting and analytics

# # 1. Library Import and Environment Setup
# 
# In this phase, all required Python libraries for data processing, transformation, security, and analysis are imported.
# 
# ### Libraries Used
# - Pandas → Data manipulation and analysis
# - NumPy → Numerical operations
# - hashlib → PII hashing and security
# - warnings → Suppressing unnecessary warnings
# 
# This setup initializes the environment for building the complete ETL pipeline.

# In[1]:


import pandas as pd
import numpy as np
import hashlib
import warnings

warnings.filterwarnings("ignore")

print("Libraries loaded successfully")

# # 2. Data Ingestion
# 
# The retail datasets are ingested from Excel source files into the Python environment using Pandas.
# 
# ### Source Datasets
# 1. product_details
#    - Contains standardized product reference data
# 
# 2. retail_data1
#    - Retail transaction data from source system 1
# 
# 3. retail_data2
#    - Retail transaction data from source system 2
# 
# ### Objectives
# - Load source datasets
# - Validate schema structure
# - Verify dataset availability
# - Prepare data for preprocessing

# In[2]:


excel_file = pd.ExcelFile(
    "Data/raw/USECASE - Data Engineering.xlsx"
)

print(excel_file.sheet_names)

# In[6]:


product_df = pd.read_excel(
    "Data/raw/USECASE - Data Engineering.xlsx",
    sheet_name="product_details"
)

retail1_df = pd.read_excel(
    
    "Data/raw/USECASE - Data Engineering.xlsx",
    sheet_name="retail_data1"
)

retail2_df = pd.read_excel(
    "Data/raw/USECASE - Data Engineering.xlsx",
    sheet_name="retail_data2"
)

# # 3. Initial Data Exploration
# 
# This phase focuses on understanding the structure and quality of the datasets.
# 
# ### Analysis Performed
# - Preview dataset records
# - Identify column names
# - Check dataset dimensions
# - Understand data types
# - Detect potential inconsistencies
# 
# ### Key Observations
# - Inconsistent category naming conventions
# - Mixed date formats
# - Product naming inconsistencies
# - Presence of Personally Identifiable Information (PII)
# - Potential duplicate records

# In[8]:


print("product data:-")
print(product_df.head())
print("retail_1 data")
print(retail1_df.head())
print("retail_2 data")
print(retail2_df.head())

# In[9]:


print("Product Table Shape:", product_df.shape)

print("Retail Data 1 Shape:", retail1_df.shape)

print("Retail Data 2 Shape:", retail2_df.shape)

# In[10]:


print(product_df.columns)

print(retail1_df.columns)

print(retail2_df.columns)

# # 4. Data Merging
# 
# The retail transaction datasets from multiple source systems are combined into a single unified dataset.
# 
# ### Objectives
# - Consolidate transactional data
# - Create a centralized dataset for transformation
# - Ensure consistent downstream processing
# 
# ### Technique Used
# - Pandas concat() function

# In[11]:


retail_df = pd.concat(
    [retail1_df, retail2_df],
    ignore_index=True
)

print("Merged Dataset Shape:", retail_df.shape)

# # 5. Missing Value Analysis
# 
# This phase identifies null and missing values across the dataset.
# 
# ### Objectives
# - Detect incomplete records
# - Identify affected columns
# - Prepare strategies for data imputation
# 
# ### Importance
# Handling missing values improves:
# - Data reliability
# - Reporting accuracy
# - Analytical consistency

# In[12]:


retail_df.isnull().sum()

# In[13]:


missing_values = retail_df.isnull().sum().reset_index()

missing_values.columns = [
    'Column_Name',
    'Missing_Value_Count'
]

print(missing_values)

# # 6. Duplicate Record Removal
# 
# Duplicate transaction records can negatively impact revenue calculations and business insights.
# 
# ### Objectives
# - Detect duplicate rows
# - Remove redundant transaction records
# - Improve data integrity
# 
# ### Technique Used
# - Pandas drop_duplicates()

# In[14]:


print("Dataset Shape Before Removing Duplicates:")

print(retail_df.shape)

# In[15]:


retail_df.drop_duplicates(inplace=True)

# In[16]:


print("Dataset Shape After Removing Duplicates:")

print(retail_df.shape)

# # 7. Data Standardization
# 
# The dataset contains inconsistent text values due to multiple source systems.
# 
# ### Standardization Activities
# - Product name normalization
# - Category value standardization
# - Text formatting corrections
# 
# ### Examples
# - ELEC → Electronics
# - FURN → Furniture
# - home appliances → Home Appliances
# 
# ### Benefits
# - Improved analytical consistency
# - Better aggregation accuracy
# - Reliable reporting

# In[17]:


retail_df['product_name'] = (
    retail_df['product_name']
    .str.strip()
    .str.title()
)

# In[18]:


category_mapping = {
    
    'ELEC': 'Electronics',
    'electronics': 'Electronics',
    
    'FURN': 'Furniture',
    'furniture': 'Furniture',
    
    'home appliances': 'Home Appliances',
    'Home Appliances': 'Home Appliances'
}

# In[20]:


retail_df['category'] = (
    retail_df['category']
    .replace(category_mapping)
)

# In[21]:


print(retail_df['category'].unique())

# ## Additional Category Standardization
# 
# Additional inconsistent category values were identified during validation and are standardized for reporting consistency.
# 
# ### Additional Corrections
# - CLOTH → Clothing
# - clothing → Clothing
# - HOME → Home Appliances

# In[28]:


category_mapping = {

    'ELEC': 'Electronics',
    'electronics': 'Electronics',

    'FURN': 'Furniture',
    'furniture': 'Furniture',

    'home appliances': 'Home Appliances',
    'Home Appliances': 'Home Appliances',
    'HOME': 'Home Appliances',

    'CLOTH': 'Clothing',
    'clothing': 'Clothing'
}

# In[30]:


retail_df['category'] = (
    
    retail_df['category']
    .replace(category_mapping)
)

# In[31]:


print(retail_df['category'].unique())

# # 8. Date Transformation and Standardization
# 
# The transaction date column contains multiple inconsistent date formats.
# 
# ### Objectives
# - Convert dates into standard datetime format
# - Handle invalid date values
# - Enable time-series analysis
# 
# ### Benefits
# - Monthly trend analysis
# - Time-based KPIs
# - Consistent reporting

# In[32]:


retail_df['transaction_date'] = pd.to_datetime(
    
    retail_df['transaction_date'],
    
    errors='coerce'
)

# In[33]:


print(retail_df['transaction_date'].head())

# # 9. Invalid Data Validation
# 
# This phase identifies and removes logically incorrect records.
# 
# ### Validation Rules
# - Quantity must be greater than zero
# - Invalid records are removed
# 
# ### Importance
# Ensures:
# - Accurate revenue calculations
# - Reliable KPI generation
# - Improved business reporting

# In[34]:


invalid_quantity = retail_df[
    
    retail_df['quantity'] <= 0
]

print(invalid_quantity.shape)

# In[35]:


retail_df = retail_df[
    
    retail_df['quantity'] > 0
]

# In[36]:


print(retail_df.shape)

# # 10. Missing Value Treatment
# 
# Missing values are handled using appropriate imputation techniques.
# 
# ### Numerical Columns
# Filled using:
# - Median values
# 
# ### Categorical Columns
# Filled using:
# - 'Unknown'
# 
# ### Benefits
# - Prevents data loss
# - Maintains analytical continuity
# - Improves reporting consistency

# In[37]:


numerical_columns = [
    
    'price',
    'quantity',
    'discount'
]

# In[38]:


for col in numerical_columns:
    
    retail_df[col].fillna(
        
        retail_df[col].median(),
        
        inplace=True
    )

# In[39]:


retail_df[numerical_columns].isnull().sum()

# In[40]:


categorical_columns = [
    
    'product_name',
    'category',
    'city',
    'payment_method'
]

# In[41]:


for col in categorical_columns:
    
    retail_df[col].fillna(
        
        'Unknown',
        
        inplace=True
    )

# In[42]:


retail_df.isnull().sum()

# # 11. PII Masking and Data Security
# 
# Personally Identifiable Information (PII) such as customer emails and phone numbers must be protected for privacy and governance compliance.
# 
# ### Security Techniques Used
# 
# 1. Email Masking
#    - Partial concealment of email addresses
# 
# 2. Phone Hashing
#    - SHA-256 hashing algorithm
# 
# ### Objectives
# - Protect customer privacy
# - Ensure secure data handling
# - Support governance and compliance standards
# 
# ### Benefits
# - Enhanced data security
# - Reduced privacy risks
# - Industry-standard protection mechanisms

# In[43]:


def mask_email(email):
    
    if pd.isnull(email):
        return email
    
    email = str(email)
    
    parts = email.split("@")
    
    if len(parts) == 2:
        
        return (
            parts[0][:2]
            + "***@"
            + parts[1]
        )
    
    return email

# In[44]:


retail_df['masked_email'] = (
    
    retail_df['email']
    .apply(mask_email)
)

# In[45]:


retail_df[
    [
        'email',
        'masked_email'
    ]
].head()

# In[46]:


import hashlib

def hash_phone(phone):
    
    return hashlib.sha256(
        
        str(phone).encode()
        
    ).hexdigest()

# In[47]:


retail_df['hashed_phone'] = (
    
    retail_df['phone']
    .apply(hash_phone)
)

# In[49]:


retail_df[
    [
        'phone',
        'hashed_phone'
    ]
].head()

# In[50]:


retail_df.drop(
    
    columns=[
        'email',
        'phone'
    ],
    
    inplace=True
)

# In[51]:


retail_df.head()

# # 12. Data Enrichment using Product Dimension Table
# 
# The retail transaction dataset is enriched using the product dimension table.
# 
# ### Objectives
# - Standardize product information
# - Validate product categories
# - Improve analytical consistency
# 
# ### Technique Used
# - Left Join / Merge operation
# 
# ### Data Modeling Concept
# This follows a dimensional modeling approach commonly used in Data Warehousing.

# In[53]:


final_df = retail_df.merge(
    
    product_df,
    
    on='product_id',
    
    how='left',
    
    suffixes=(
        '_transaction',
        '_master'
    )
)

# In[54]:


final_df.head()

# In[56]:


final_df['final_product_name'] = (
    
    final_df['product_name_master']
    
    .combine_first(
        
        final_df['product_name_transaction']
    )
)

# In[57]:


final_df['final_category'] = (
    
    final_df['category_master']
    
    .combine_first(
        
        final_df['category_transaction']
    )
)

# In[58]:


final_df[
    [
        'final_product_name',
        'final_category'
    ]
].head()

# # 13. Business KPI Generation
# 
# Business KPIs are generated to support business intelligence reporting and analytics.
# 
# ### KPIs Calculated
# - Total Revenue
# - Revenue by Category
# - Revenue by City
# - Monthly Sales Trend
# - Top Selling Products
# - Average Order Value
# 
# ### Business Impact
# These KPIs help management:
# - Monitor business performance
# - Identify revenue trends
# - Analyze regional sales
# - Understand customer purchasing behavior

# In[59]:


final_df['Revenue'] = (
    
    final_df['price_transaction']
    
    * final_df['quantity']
    
) * (
    
    1 - final_df['discount']
)

# In[60]:


final_df[
    [
        'price_transaction',
        'quantity',
        'discount',
        'Revenue'
    ]
].head()

# In[61]:


total_revenue = (
    
    final_df['Revenue']
    .sum()
)

# In[62]:


print("Total Revenue:")

print(total_revenue)

# In[63]:


category_revenue = (
    
    final_df.groupby(
        
        'final_category'
    )['Revenue']
    
    .sum()
    
    .reset_index()
)

# In[65]:


category_revenue

# In[66]:


city_revenue = (
    
    final_df.groupby(
        
        'city'
    )['Revenue']
    
    .sum()
    
    .reset_index()
)

# In[67]:


city_revenue

# In[68]:


top_products = (
    
    final_df.groupby(
        
        'final_product_name'
    )['quantity']
    
    .sum()
    
    .sort_values(
        ascending=False
    )
    
    .reset_index()
)

# In[69]:


top_products.head(10)

# In[71]:


final_df['Month'] = (
    
    final_df['transaction_date']
    
    .dt.month_name()
)

# In[72]:


monthly_sales = (
    
    final_df.groupby(
        
        'Month'
    )['Revenue']
    
    .sum()
    
    .reset_index()
)

# In[74]:


monthly_sales

# In[75]:


average_order_value = (
    
    final_df['Revenue']
    .mean()
)

# In[76]:


print("Average Order Value:")

print(average_order_value)

# In[77]:


payment_analysis = (
    
    final_df.groupby(
        
        'payment_method'
    )['Revenue']
    
    .sum()
    
    .reset_index()
)

# In[79]:


payment_analysis

# # 14. Final Curated Dataset Export
# 
# The transformed and validated dataset is exported as the final curated dataset.
# 
# ### Objectives
# - Create analytics-ready data
# - Support Power BI reporting
# - Store cleaned and transformed output
# 
# ### Output Format
# - CSV file
# 
# ### Usage
# This dataset serves as the primary source for business intelligence dashboards and reporting.

# In[80]:


final_df.to_csv(
    
    "Data/processed/final_retail_dataset.csv",
    
    index=False
)

print(
    "Final Curated Dataset Exported Successfully"
)

# In[ ]:



