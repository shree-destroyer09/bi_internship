# Data Analytics – Internship Project 1: Superstore Sales Dashboard

## 📊 Project Overview
This project demonstrates a complete data analytics workflow using the **Global Superstore Dataset (2014-2017)**. 
We created an interactive Power BI dashboard and Python-based analysis to uncover sales performance, profit trends, 
and customer segmentation insights.

---

## 🎯 Key Metrics & KPIs

| Metric | Value |
|--------|-------|
| **Total Revenue** | $2,297,200.86 |
| **Total Profit** | $286,397.02 |
| **Profit Margin** | 12.47% |
| **Total Orders** | 5,009 |
| **Average Order Value** | $229.86 |
| **Unique Customers** | 793 |

---

## 📈 Dashboard Visualizations

### 1. Sales by Region
<iframe src="assets/01_sales_by_region.html" width="100%" height="450" frameborder="0"></iframe>
**Key Insight:** West region dominates with $725,457.82 in sales, followed by East region at $678,781.24.

---

### 2. Sales Distribution by Category
<iframe src="assets/02_sales_by_category.html" width="100%" height="450" frameborder="0"></iframe>
**Key Insight:** Technology leads with 36.4% of total sales ($836,154), followed by Furniture and Office Supplies.

---

### 3. Top 10 Products by Sales
<iframe src="assets/03_top_products.html" width="100%" height="550" frameborder="0"></iframe>
**Key Insight:** Canon imageCLASS 2200 Advanced Copier is the top-selling product with $61,599.82 in sales.

---

### 4. Profit by Region
<iframe src="assets/04_profit_by_region.html" width="100%" height="450" frameborder="0"></iframe>
**Key Insight:** West region also leads in profitability with $91,636.45 profit, but all regions are profitable.

---

### 5. Monthly Sales & Profit Trends
<iframe src="assets/05_monthly_trend.html" width="100%" height="450" frameborder="0"></iframe>
**Key Insight:** Clear seasonal patterns visible with peaks in November-December (holiday season) and September.

---

### 6. Sales & Profit by Customer Segment
<iframe src="assets/06_segment_analysis.html" width="100%" height="450" frameborder="0"></iframe>
**Key Insight:** Consumer segment drives 60% of sales but Home Office has the highest profit margin (14.03%).

---

### 7. Top 10 States by Sales
<iframe src="assets/07_top_states.html" width="100%" height="450" frameborder="0"></iframe>
**Key Insight:** California leads with $458,505.70 in sales, followed by Texas and New York.

---

## 📁 Project Structure

```
internship/1/
├── Data/
│   ├── Sample - Superstore.csv           # Original dataset (2.2 MB, 9,994 rows)
│   ├── Superstore_Cleaned.csv            # Cleaned dataset for Power BI
│   ├── Dashboard_Analysis.ipynb          # Python analysis notebook
│   └── global-superstore-dataset-data-exploration.ipynb
│
├── PowerBI_Reports/
│   └── 1.pbix                            # Power BI dashboard file
│
├── Documentation/
│   ├── project_notes.md
│   └── insights.md
│
├── assets/                               # Exported visualizations
│   ├── 01_sales_by_region.html
│   ├── 02_sales_by_category.html
│   ├── 03_top_products.html
│   ├── 04_profit_by_region.html
│   ├── 05_monthly_trend.html
│   ├── 06_segment_analysis.html
│   └── 07_top_states.html
│
├── README.md                             # This file
├── GETTING_STARTED.md
├── Setup_Visuals_and_Push.ipynb
└── .git/

```

---

## 🛠️ Technology Stack

- **Data Analysis:** Python (Pandas, NumPy)
- **Visualization:** Plotly, Matplotlib, Seaborn, Power BI
- **Dataset Source:** Kaggle - saidhamedsaidmohamed/superstore-sales-dataset
- **Version Control:** Git & GitHub

---

## 📊 Dataset Overview

| Property | Value |
|----------|-------|
| **Records** | 9,994 transactions |
| **Columns** | 21 features |
| **Date Range** | Jan 2014 - Dec 2017 |
| **Regions** | 4 (West, East, Central, South) |
| **Categories** | 3 (Furniture, Office Supplies, Technology) |
| **Sub-Categories** | 17 |
| **Unique Products** | 1,850 |
| **Customers** | 793 unique customers |
| **Segments** | 3 (Consumer, Corporate, Home Office) |

---

## 📝 Key Insights

### Sales Performance
- **West region** is the sales leader with $725K revenue
- **Technology products** generate the highest revenue (36.4%)
- **Canon printers & copiers** are top-performing products

### Profit Analysis
- **Overall profit margin:** 12.47%
- **Home Office segment:** Highest profit margin (14.03%)
- **Consumer segment:** Largest revenue driver (60% of sales)

### Geographic Insights
- **Top 5 states:** California, Texas, New York, Pennsylvania, Washington
- **Strong markets:** West and East coasts show highest concentration

### Seasonal Patterns
- **Peak season:** November-December (holiday shopping)
- **Second peak:** September
- **Consistent growth:** Year-over-year revenue increase

---

## 🚀 How to Use

### View the Dashboard Locally
1. Open `PowerBI_Reports/1.pbix` in Power BI Desktop
2. Interact with slicers: Region, Category, Segment, Year
3. Hover over charts for detailed information

### Run the Analysis
```bash
jupyter notebook Data/Dashboard_Analysis.ipynb
```

### Recreate Visuals
```bash
jupyter notebook Export_Visuals_and_Push.ipynb
```

---

## 🎓 Learning Outcomes

✅ Data cleaning & transformation with Pandas  
✅ Creating interactive visualizations with Plotly  
✅ Building Power BI dashboards with filters & slicers  
✅ Exploratory data analysis (EDA) techniques  
✅ Business insight extraction from data  
✅ Git workflow & GitHub collaboration  

---

## 📌 Next Steps

- Add predictive models (forecasting, clustering)
- Create drill-down capabilities in Power BI
- Automate dashboard refresh with Power BI Gateway
- Deploy as Power BI Service app for team access

---

## 👤 Author
**Name:** Kalakrit  
**Project Date:** May 2026  
**Internship:** Data Analytics Program  

---

## 📄 License
This project is for educational purposes.

---

**Last Updated:** May 30, 2026
