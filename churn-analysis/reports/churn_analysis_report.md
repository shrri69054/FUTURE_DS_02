# Customer Retention & Churn Analysis Report
**Future Interns – Data Science & Analytics Task 2 (2026)**  
*Prepared for: Product Manager / Business Stakeholders*

---

## Executive Summary

This report presents a comprehensive analysis of customer churn behavior across a simulated Telco subscriber base of **7,043 customers**. The analysis identifies that **21.2% of customers have churned**, representing a monthly recurring revenue (MRR) loss of approximately **$110,000/month**.

Key finding: churn is not random — it is strongly predicted by contract type, service tier, and onboarding experience. Targeted interventions could realistically reduce churn by **8–12 percentage points**.

---

## 1. Dataset Overview

| Attribute | Value |
|-----------|-------|
| Total customers | 7,043 |
| Churned customers | ~1,491 |
| Retained customers | ~5,552 |
| Overall churn rate | 21.2% |
| Avg tenure (churned) | ~17 months |
| Avg tenure (retained) | ~38 months |
| Avg monthly charge (churned) | ~$74 |
| Avg monthly charge (retained) | ~$55 |

The dataset includes customer demographics, service subscriptions, contract details, payment methods, and monthly billing information.

---

## 2. Churn Rate Analysis

### 2.1 Overall Churn
The 21.2% churn rate is within the range commonly seen in telecommunications (15–25%), but leaves significant room for improvement. Every 1% reduction in churn at this scale equates to approximately **$5,200/month** in recovered MRR.

### 2.2 Churn by Contract Type

| Contract | Churn Rate |
|----------|-----------|
| Month-to-month | ~43% |
| One year | ~11% |
| Two year | ~3% |

**Insight:** Month-to-month customers churn at nearly **14× the rate** of two-year contract holders. This is the single largest churn predictor in the dataset.

### 2.3 Churn by Internet Service

| Internet Service | Churn Rate |
|-----------------|-----------|
| Fiber Optic | ~30% |
| DSL | ~19% |
| No Internet | ~7% |

**Insight:** Fiber optic customers — despite paying the most — show the highest churn. This suggests a quality-vs-expectation gap: customers paying premium prices are more likely to leave if experience doesn't match cost.

---

## 3. Customer Lifecycle & Cohort Analysis

### 3.1 Retention by Tenure Cohort

| Tenure | Retention Rate | Risk Level |
|--------|---------------|-----------|
| 0–6 months | ~63% | 🔴 Very High |
| 7–12 months | ~73% | 🟡 High |
| 13–24 months | ~81% | 🟡 Medium |
| 25–36 months | ~88% | 🟢 Low |
| 37–48 months | ~91% | 🟢 Very Low |
| 49–72 months | ~93% | 🟢 Very Low |

**Insight:** The first 6 months are the highest-risk window. If a customer survives past month 12, their probability of long-term retention increases dramatically. This suggests onboarding quality is a key lever.

### 3.2 Customer Lifetime Value Implications
Churned customers have an average tenure of ~17 months vs ~38 months for retained customers. At an average monthly charge of $74, a churned customer generates approximately **$1,258 total revenue**, compared to **$2,090** for a retained customer — a **$832 LTV gap per customer**.

---

## 4. Key Retention Drivers

### 4.1 Services That Reduce Churn

| Service Add-on | Churn Rate (with) | Churn Rate (without) |
|---------------|-------------------|-----------------------|
| Online Security | ~14% | ~27% |
| Tech Support | ~14% | ~27% |
| Online Backup | ~17% | ~24% |

Customers with security and support add-ons churn at roughly **half the rate** of those without. These services increase switching costs and perceived value.

### 4.2 Payment Method Impact

| Payment Method | Churn Rate |
|---------------|-----------|
| Electronic check | ~27% |
| Mailed check | ~18% |
| Bank transfer (auto) | ~16% |
| Credit card (auto) | ~15% |

Electronic check users churn at significantly higher rates. This may indicate less financial commitment or more friction in the billing experience.

### 4.3 Senior Citizens
Senior citizens (16% of the base) show modestly higher churn rates, suggesting they may benefit from simplified product tiers or proactive support outreach.

---

## 5. Revenue Impact

### 5.1 Monthly Revenue at Risk
- **Total monthly charges across all customers:** ~$457,000
- **MRR from churned customers lost:** ~$110,000/month
- **Annual revenue loss from churn:** ~$1.32 million

### 5.2 Churn by Charge Band

Higher-paying customers churn at higher rates, which is particularly damaging to MRR. The >$90/month segment — likely heavy Fiber + add-on users — represents the highest revenue at risk.

---

## 6. Business Recommendations

### 🔴 Priority 1: Contract Conversion Campaign
**Action:** Offer month-to-month customers a targeted 15–20% discount to switch to an annual plan.  
**Rationale:** Month-to-month customers at 43% churn are 4× more expensive to serve than annual customers.  
**Expected Impact:** Converting 20% of M2M customers to annual plans could save ~$22,000/month in MRR.

### 🔴 Priority 2: First 90 Days Onboarding Program
**Action:** Implement a structured onboarding journey for new customers — welcome email series, check-in calls at day 30, and a proactive product tour.  
**Rationale:** 37% of new customers (0–6 months) churn. Reducing this to 25% would retain hundreds more customers annually.  
**Expected Impact:** ~$650,000/year in additional LTV.

### 🟡 Priority 3: Add-on Bundling at Signup
**Action:** Bundle Online Security and Tech Support into all new customer plans (or offer them free for 3 months).  
**Rationale:** These add-ons cut churn in half. Customers who adopt them during onboarding are far less likely to leave.  
**Expected Impact:** Reduces churn rate 5–8 percentage points among add-on adopters.

### 🟡 Priority 4: Payment Method Migration
**Action:** Incentivize electronic check users to switch to automatic payment (credit card or bank transfer) with a small monthly discount.  
**Rationale:** Auto-pay reduces friction, reduces missed payments, and correlates with ~12% lower churn.

### 🟢 Priority 5: Loyalty & Tenure Rewards
**Action:** Introduce milestone rewards at 12, 24, and 36 months (free month, service upgrade, etc.).  
**Rationale:** Long-tenure customers are highly loyal — rewarding them cements that loyalty and generates referrals.

---

## 7. Conclusion

Customer churn at 21.2% is manageable but costly. The data shows that churn is concentrated around three core risk factors: **flexible contracts**, **high-cost services without perceived value**, and **poor early-stage retention**.

The good news: these are all addressable. Businesses that execute contract conversion campaigns, improve onboarding, and increase add-on adoption can realistically reduce churn to **12–14%** within 12 months — recovering over **$500,000 in annual MRR**.

The path from analytics to revenue is clear. The data supports action.

---

*Report prepared using Python (Pandas, Matplotlib, Seaborn) on a simulated Telco dataset. All figures are derived from data analysis.*
