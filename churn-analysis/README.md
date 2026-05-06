# 📊 Customer Retention & Churn Analysis
### Future Interns – Data Science & Analytics Task 2 (2026)

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🎯 Project Overview

This project performs a **comprehensive customer churn and retention analysis** on a simulated Telco dataset of **7,043 customers**. The goal is to identify key churn drivers, quantify revenue impact, and deliver actionable recommendations — presented as if advising a real SaaS or subscription business.

> 💡 **Business Question:** *Why are customers leaving, and what can we do to keep them?*

---

## 📂 Repository Structure

```
customer-churn-analysis/
│
├── data/
│   ├── telco_churn.csv          # Simulated dataset (7,043 customers)
│   └── summary_stats.csv        # Key KPIs summary
│
├── scripts/
│   ├── generate_data.py         # Synthetic dataset generator
│   └── churn_analysis.py        # Main analysis + chart generation
│
├── dashboard/
│   ├── 01_executive_summary.png # KPIs + top-level churn overview
│   ├── 02_churn_drivers.png     # Segment-level churn deep dive
│   ├── 03_cohort_retention.png  # Tenure cohort retention analysis
│   ├── 04_revenue_impact.png    # MRR loss & charge band analysis
│   └── 05_correlation_heatmap.png # Feature correlation matrix
│
├── reports/
│   └── churn_analysis_report.md # Full written analysis & recommendations
│
└── README.md
```

---

## 📈 Key Findings

| Metric | Value |
|--------|-------|
| Total Customers | 7,043 |
| Churned | ~1,491 |
| Churn Rate | **21.2%** |
| Avg Monthly Charge (Churned) | **~$74** |
| Avg Monthly Charge (Retained) | **~$55** |
| Monthly Revenue at Risk | **~$110,000** |

### 🔴 Top Churn Drivers
1. **Month-to-month contracts** → ~43% churn rate (vs 11% for annual)
2. **Fiber optic internet** → ~30% churn rate (vs 19% DSL)
3. **Electronic check payment** → higher churn than auto-pay
4. **No Online Security or Tech Support add-ons** → ~2× churn risk
5. **New customers (0–6 months tenure)** → highest vulnerability window

### 🟢 Retention Strengths
- Customers on **2-year contracts** churn at only ~3%
- Customers with **Tech Support** and **Online Security** show significantly lower churn
- Long-tenure customers (36+ months) are highly loyal (~8% churn)

---

## 📊 Dashboard Preview

### 1. Executive Summary
![Executive Summary](dashboard/01_executive_summary.png)

### 2. Churn Drivers
![Churn Drivers](dashboard/02_churn_drivers.png)

### 3. Cohort Retention
![Cohort Retention](dashboard/03_cohort_retention.png)

### 4. Revenue Impact
![Revenue Impact](dashboard/04_revenue_impact.png)

### 5. Correlation Heatmap
![Correlation Heatmap](dashboard/05_correlation_heatmap.png)

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core analysis language |
| Pandas | Data manipulation & cohort analysis |
| NumPy | Numerical computations |
| Matplotlib | Chart generation |
| Seaborn | Statistical visualizations |

---

## 🚀 How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/customer-churn-analysis.git
cd customer-churn-analysis
```

### 2. Install Dependencies
```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
```

### 3. Generate Dataset
```bash
python scripts/generate_data.py
```

### 4. Run Full Analysis
```bash
python scripts/churn_analysis.py
```

All charts will be saved to the `dashboard/` folder.

---

## 💼 Business Recommendations

| Priority | Action | Expected Impact |
|----------|--------|----------------|
| 🔴 High | Offer month-to-month customers a discounted annual plan | Reduce churn 15–20% |
| 🔴 High | Create a "first 6 months" onboarding program | Reduce early churn 10–15% |
| 🟡 Medium | Bundle Tech Support + Security at signup | Reduce add-on related churn |
| 🟡 Medium | Migrate electronic-check users to auto-pay | Reduce payment-friction churn |
| 🟢 Low | Loyalty rewards for 12+ month customers | Increase LTV by 5–10% |

---

## 📬 About This Project

This project was completed as part of **Future Interns – Data Science & Analytics Task 2 (2026)**.  
It simulates a real-world analyst role: cleaning data, building cohort models, and delivering business-ready recommendations.

**Skills demonstrated:**
- Customer retention & churn analysis
- Cohort segmentation & lifecycle modeling
- Revenue impact quantification
- Business-focused storytelling with data

---

## 📄 License

This project is licensed under the MIT License.
