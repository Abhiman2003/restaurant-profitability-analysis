# 🍽️ Restaurant Profitability Analysis Dashboard

[🌐 Live Dashboard](https://restaurant-profitability-analysis-vwvdxaxw2brdmeavoeptyd.streamlit.app/) | [📂 GitHub Repository](https://github.com/Abhiman2003/restaurant-profitability-analysis)

### Cost Structure and Channel-Wise Profitability Analysis for Multi-Channel Restaurants

An end-to-end Data Analytics project focused on understanding restaurant profitability, cost structures, and sales channel performance using Python, SQL concepts, Pandas, data visualization, and Streamlit.

The project analyzes restaurant performance across **In-store, Uber Eats, DoorDash, and Self-delivery** channels to identify profitable business segments, cost-related challenges, and potential opportunities for improving profitability.

---

## 📌 Project Overview

High revenue does not always mean high profitability. Restaurants operating through online delivery platforms may experience significant commission costs, while operating expenses and delivery costs can further reduce their profit margins.

This project investigates these challenges using a dataset containing **1,696 restaurant records and 60 analytical features**.
The analysis focuses on understanding:

- Which sales channels generate the highest profit margins?
- How do restaurant segments affect profitability?
- Which cuisine types perform better?
- How do COGS, OPEX, commissions, and delivery costs affect profitability?
- What happens to estimated profit when commission and delivery costs are reduced?
- Which restaurants are profitable and which are loss-making?

---

## 🎯 Business Objectives

1. Analyze revenue and profitability across different sales channels.
2. Compare restaurant performance by segment, cuisine, and region.
3. Understand the impact of operating costs and platform commissions.
4. Identify profitable and loss-making restaurants.
5. Evaluate potential cost-saving opportunities through what-if analysis.
6. Develop an interactive dashboard for business decision-making.

---

## 📂 Dataset Information

| Description | Details |
|---|---|
| Dataset | SkyCity Auckland Restaurants & Bars |
| Records | 1,696 |
| Original Columns | 30 |
| Engineered Features | 13 |
| Final Analytical Columns | 60 |
| Restaurant Segments | Cafe, QSR, Full-service, Ghost Kitchen |
| Sales Channels | In-store, Uber Eats, DoorDash, Self-delivery |
| Cuisine Categories | 8 |
| Regions | 4 |

### Important Dataset Columns

- `RestaurantID`
- `RestaurantName`
- `Segment`
- `CuisineType`
- `Subregion`
- `TotalRevenue`
- `TotalOrders`
- `TotalNetProfit`
- `ProfitMargin`
- `COGSRate`
- `OPEXRate`
- `CommissionRate`
- `DeliveryCostPerOrder`

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and feature engineering |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization and heatmaps |
| SQL / SQLite | Database querying and data analysis |
| JupyterLab | Exploratory analysis and development |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control and project hosting |

---

## 🔍 Project Workflow

### 1. Data Understanding and Cleaning

- Loaded and explored the original dataset.
- Checked dataset dimensions and data types.
- Examined missing values and duplicate records.
- Validated important numerical columns.
- Explored categorical variables and restaurant segments.

### 2. Feature Engineering

Created additional analytical features, including:

- Total Revenue
- Total Orders
- Total Net Profit
- Profit Margin
- Total Delivery Orders
- Channel-wise Revenue Shares
- Channel-wise Profit Margins
- Profit Per Order

### 3. Exploratory Data Analysis (EDA)

Performed analysis across:

- Restaurant segments
- Cuisine types
- Geographical regions
- Sales channels
- Revenue and profitability
- Cost structures
- Loss-making restaurants
- Correlation analysis

### 4. Advanced Profitability Analysis

Additional analysis included:

- Profit per order comparison
- Commission sensitivity analysis
- Self-delivery cost sensitivity
- Profitability variability across channels
- Restaurant profitability comparison
- Estimated platform commission costs
- Self-delivery cost coverage analysis

### 5. Interactive Dashboard Development

Developed a Streamlit dashboard to explore the analytical results through interactive filters, charts, heatmaps, and what-if scenarios.

---

## 📊 Key Business Findings

### Restaurant Segment Analysis

| Segment | Average Profit Margin |
|---|---:|
| Ghost Kitchen | 22.03% |
| Cafe | 15.92% |
| QSR | 14.79% |
| Full-service | -5.92% |

Ghost Kitchen recorded the highest average profit margin, while Full-service restaurants showed negative average profitability.

### Cuisine Analysis

| Cuisine | Average Profit Margin |
|---|---:|
| Pizza | 14.84% |
| Burgers | 12.87% |
| Chinese | 10.64% |
| Thai | 9.16% |
| Indian | 8.97% |
| Japanese | 8.64% |
| Chicken Dishes | 8.11% |
| Kebabs/Mediterranean | 6.18% |

Pizza recorded the highest average profit margin among the analyzed cuisine categories.

### Sales Channel Analysis

| Sales Channel | Average Profit Margin |
|---|---:|
| In-store | 30.82% |
| Self-delivery | 22.60% |
| DoorDash | 0.79% |
| Uber Eats | 0.79% |

In-store sales showed the highest average channel profitability, followed by self-delivery.

### Loss-Making Restaurants

- Total loss-making restaurants: **408**
- Percentage of restaurants: **24.06%**
- All identified loss-making restaurants belonged to the Full-service segment.

### Cost Structure

| Cost Component | Average Rate |
|---|---:|
| COGS | 28.01% |
| OPEX | 41.16% |
| Platform Commission | 30.03% |

These are separately calculated average rates and should not be added together because their calculation bases may differ.

---

## 🖥️ Streamlit Dashboard Features

The interactive dashboard includes:

1. **Business Overview**
   - Total restaurants
   - Total revenue
   - Total net profit
   - Overall profit margin
   - Loss-making restaurants

2. **Channel-wise Profit Comparison**
   - In-store
   - Uber Eats
   - DoorDash
   - Self-delivery

3. **Profit Margin Waterfall Analysis**
   - Revenue
   - Costs and other adjustments
   - Net profit

4. **Cost Component Breakdown**
   - COGS
   - OPEX
   - Platform commission
   - Delivery costs

5. **Profitability Heatmaps**
   - Cuisine-wise channel profitability
   - Segment-wise channel profitability

6. **Interactive Filters**
   - Restaurant segment
   - Cuisine type
   - Region
   - Sales channel selector

7. **What-If Analysis**
   - Platform commission reduction slider
   - Self-delivery cost reduction slider
   - Estimated adjusted profitability

8. **Data Export**
   - Download filtered restaurant data as CSV.

---

## 📈 Key Analytical Metrics

**Profit Margin**

`Profit Margin = (Net Profit / Revenue) × 100`

**Profit Per Order**

`Profit Per Order = Net Profit / Total Orders`

**Commission Drag Index**

`Commission Drag Index = (Estimated Platform Commission Cost / Total Platform Revenue) × 100`

**Estimated Cost Savings**

`Cost Savings = Current Cost × Reduction Percentage`

---

## 🚀 Run the Project Locally

### Prerequisites

- Python 3.10 or later
- Anaconda or Python environment
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/Abhiman2003/restaurant-profitability-analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd restaurant-profitability-analysis
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

---

## 📁 Project Structure

```text
restaurant-profitability-analysis/
│
├── data/
│   ├── SkyCity Auckland Restaurants & Bars.csv
│   ├── restaurant_feature_engineered.csv
│   └── restaurant_final.csv
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_feature_engineering.ipynb
│   └── Exploratory Data Analysis (EDA).ipynb
│
├── reports/
│   ├── channel_comparison.csv
│   ├── top_10_profit.csv
│   ├── bottom_10_profit.csv
│   └── other analysis reports
│
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚠️ Limitations and Assumptions

- Results depend on the definitions and assumptions used in the source dataset.
- The dataset represents a point-in-time analysis and does not provide time-series information.
- Commission reduction scenarios assume that savings directly improve net profit.
- Self-delivery cost reduction scenarios assume that savings flow directly into net profit.
- The waterfall chart shows the residual difference between revenue and net profit; it is not an independently verified breakdown of individual costs.
- Self-delivery ROI is a provisional metric and should not be interpreted as formal investment ROI without further validation.
- Correlation does not establish causation.
- Financial assumptions should be validated before using the analysis for actual business decisions.

---

## 💡 Business Recommendations

1. Investigate the high operating costs and negative profitability of Full-service restaurants.
2. Study the operating model of Ghost Kitchens to understand their stronger margins.
3. Prioritize strategies that strengthen higher-margin sales channels, particularly in-store and self-delivery.
4. Review platform commission arrangements and delivery-related expenses.
5. Investigate loss-making restaurants to identify opportunities for cost optimization.
6. Use cuisine and regional profitability insights to support business planning.

---

## 👨‍💻 Author

**Abhiman Guchhait**

B.Tech in Computer Science and Engineering

GitHub: [Abhiman2003](https://github.com/Abhiman2003)

Project Repository: [Restaurant Profitability Analysis](https://github.com/Abhiman2003/restaurant-profitability-analysis)

---

*This project was developed as part of my Data Analytics portfolio to demonstrate practical skills in data cleaning, feature engineering, exploratory data analysis, business analysis, data visualization, and interactive dashboard development.*
