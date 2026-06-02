# Getting Started with Superstore Sales Dataset

## ✅ What We've Set Up
- Kaggle CLI installed
- Your API credentials configured (KAGGLE_USERNAME and KAGGLE_KEY set)
- Downloaded the **Superstore Sales Dataset Kernel** from saidhamedsaidmohamed
- Ready to use: `superstore_dataset.csv` (2019-2022 data)

## 📊 Dataset Details
- **Source**: Kaggle - Superstore Dataset 2019-2022
- **Author**: saidhamedsaidmohamed
- **Main File**: `superstore_dataset.csv`
- **Key Columns**:
  - Sales, Profit metrics
  - Product name, Category, Subcategory
  - Customer, Segment
  - Region, State, City, Country
  - Dates (Order date, Ship date)
  - Manufacturing details

## 📊 Next Steps for Power BI

### Option 1: Download CSV Directly (RECOMMENDED)
1. Go to: https://www.kaggle.com/code/saidhamedsaidmohamed/superstore-sales-dataset
2. Look for the dataset link in the notebook
3. Download `superstore_dataset.csv`
4. Save to: `Data/superstore_dataset.csv`
5. Open in Power BI: Get Data → CSV

### Option 2: Use the Kernel Analysis
The kernel `superstore-sales-dataset.ipynb` already shows:
- Top 5 selling products
- Top 5 profit products
- Sales by category (bar & pie charts)
- Regional sales & profit analysis
- And more EDA insights

You can reference this for dashboard design ideas in Power BI.

## 🔧 Using the Setup Script
Run the PowerShell script to automate the download:
```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\setup.ps1
```

## 📁 Expected Data Structure
Once you have the data, your folder should look like:
```
Data/
├── superstore.csv          # Main dataset
└── (other related files)
```

## 💡 Power BI Dashboard Ideas (Based on This Dataset)

Based on the kernel analysis, create visualizations for:

1. **Sales Performance**
   - Total Sales & Profit (KPI cards)
   - Sales trends over time (2019-2022)
   - Monthly/Quarterly seasonality

2. **Product Analysis**
   - Top 5 Selling Products (Bar chart)
   - Top 5 Profit Products (May differ from sales!)
   - Sales by Category (Pie/Donut chart)
   - Sales by Subcategory (Table)

3. **Geographic Analysis**
   - Revenue by Region (Map/Bar)
   - Revenue by State
   - Revenue by City (Top 10)

4. **Customer Segmentation**
   - Sales by Segment (Consumer, Corporate, Home Office)
   - Profit by Segment
   - Manufacturer analysis

5. **Dynamic Slicers**
   - Date range (2019-2022)
   - Category filter
   - Region/State filter
   - Segment filter

## 🔐 IMPORTANT: Security Reminder
**Regenerate your Kaggle API token immediately:**
1. Go to https://www.kaggle.com/settings/account
2. Click "Delete" on your API token section
3. Click "Create New API Token" to generate a new one
4. Keep it private and never share it

Your token has been exposed in this conversation and should be regenerated for security.
