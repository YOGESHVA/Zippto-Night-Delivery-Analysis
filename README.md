# 🌙 Zippto – Midnight Free Delivery Experiment Analysis

**End-to-End Data Analytics Project | Python | MySQL | Power BI | A/B Testing**

## 📌 Project Overview

This project analyzes the business impact of Zippto's Midnight Free Delivery Experiment, where customers were offered free delivery on orders placed between **12:00 AM and 4:00 AM (IST)**.

The objective was to evaluate whether free delivery increased customer activity and order frequency while maintaining healthy contribution margins.

The analysis uses customer, order, store, rider, and experiment assignment data to generate actionable business insights and support a data-driven decision.

---

## 🎯 Business Objectives

- Evaluate the impact of free delivery on midnight order frequency.
- Compare customer conversion between control and treatment groups.
- Analyze Average Order Value (AOV) and contribution margin.
- Measure the financial impact of delivery incentives and operating costs.
- Evaluate experiment results using statistical testing.
- Recommend whether Zippto should expand the free-delivery program.

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning, preprocessing and validation |
| Pandas | Data manipulation and analysis |
| MySQL | Business analysis and SQL queries |
| Power BI | Interactive dashboards and visualizations |
| DAX | KPI calculations and business measures |
| Statistical Testing | A/B testing and hypothesis testing |
| Excel / Power Query | Data inspection and transformation |

---

## 📂 Project Structure

```text
Zippto-Night-Delivery-Analysis/
│
├── Dashboard/
│   └── Zippto_Analysis.pbix
│
├── Python/
│   ├── Cost Ride by Hour.py
│   ├── cost_sheet.py
│   ├── customers.py
│   ├── Data Validation.py
│   ├── Data Validation_2.py
│   ├── Experiment Assignment.py
│   ├── experiment_clean.py
│   ├── Orders.py
│   ├── Riders.py
│   └── Stores.py
│
├── Report/
│   ├── AI Usage & Judgment Report..txt
│   ├── Business Recommendation Report.txt
│   └── Questions and Answers.txt
│
├── SQL/
│   └── Business_Analysis.sql
│
├── .gitignore
└── README.md
```

**Note:** Dataset files are excluded from this public repository. The analysis scripts and reports are included.

---

## 🔄 Project Workflow

1. **Data Understanding:** Inspected the raw datasets and understood the experiment structure.
2. **Data Cleaning:** Used Python and Pandas to clean, transform and validate the datasets.
3. **SQL Analysis:** Used MySQL to answer business questions related to orders, customers, delivery performance and revenue.
4. **A/B Testing:** Compared control and free-delivery groups using statistical methods.
5. **Power BI Dashboard:** Developed interactive reports to visualize business performance.
6. **Business Recommendation:** Evaluated financial sustainability and prepared a recommendation for decision-makers.

---

## 📊 Key Business Findings

The experiment included **42,000 assigned customers**.

| Metric | Control Group | Free Delivery Group |
|---|---:|---:|
| Assigned Customers | 20,902 | 21,098 |
| Night Delivered Orders | 13,589 | 15,754 |
| Conversion Rate | 21.18% | 21.53% |
| Average Order Value | ₹474.54 | ₹475.54 |
| Variable Contribution per Order | ₹61.99 | ₹37.26 |

### Key Insights

**1. Order Frequency**
- Night order frequency increased by approximately **14.85%** in the free-delivery group.
- This indicates higher ordering activity among customers assigned to the treatment group.

**2. Conversion Rate**
- Conversion increased from 21.18% to 21.53%.
- The difference was not statistically significant (p-value = 0.3773).
- Therefore, there is insufficient evidence of a conversion improvement.

**3. Average Order Value**
- AOV was approximately ₹1 higher in the free-delivery group.
- The increase was small.

**4. Contribution Margin**
- Variable contribution per order decreased from ₹61.99 to ₹37.26.
- Free delivery increased order activity but reduced contribution per order.

---

## 📈 Statistical Analysis

The experiment was evaluated using statistical methods to understand whether the observed differences were meaningful.

| Analysis | Result |
|---|---|
| Conversion Rate Comparison | Not statistically significant |
| Conversion p-value | 0.3773 |
| Conversion Difference | +0.35 percentage points |
| Order Frequency Comparison | Statistically significant |
| Customer-Level GMV Comparison | Statistically significant |

The results suggest that increased order frequency does not automatically translate into improved profitability.

---

## 💡 Business Recommendation

**Recommendation: Do not proceed with a broad rollout of midnight free delivery based on the current results.**

Although free delivery increased night order frequency, conversion improvement was not statistically significant and variable contribution per order declined.

Zippto should consider:

- Running a targeted free-delivery experiment.
- Testing minimum order value conditions.
- Identifying customer segments with higher incremental profitability.
- Monitoring contribution margin alongside order growth.
- Evaluating fixed operating costs before expanding the program.

The final decision should be based on incremental profitability rather than order volume alone.

---

## 📊 Power BI Dashboard

The Power BI dashboard provides an interactive view of the experiment, including business performance, customer behaviour, order trends and financial metrics.

**Dashboard file:** `Dashboard/Zippto_Analysis.pbix`

To explore the dashboard, download the PBIX file and open it using Microsoft Power BI Desktop.

**Live Dashboard:** [Add your published Power BI dashboard link here]

---

## 📄 Project Reports

- **Business Recommendation Report:** Detailed business findings and CFO recommendation.
- **AI Usage & Judgment Report:** Documents how AI was used and how outputs were verified.
- **Questions and Answers:** Business questions and corresponding SQL analysis.

---

## ⚠️ Important Considerations

- The experiment findings should be interpreted within the available dataset and experiment period.
- Statistical significance does not automatically establish business profitability.
- Fixed night-store costs were allocated proportionally between groups for financial reporting. This allocation should not be interpreted as the incremental fixed cost caused by free delivery.
- Dataset files are not included in this public repository.

---

## 👨‍💻 Author

**Yogesh Varma**

Aspiring Data Analyst | Python | SQL | Power BI | Excel | Data Analytics

**GitHub:** [YOGESHVA](https://github.com/YOGESHVA)

**Project Repository:** [Zippto Night Delivery Analysis](https://github.com/YOGESHVA/Zippto-Night-Delivery-Analysis)

---

*This project demonstrates an end-to-end data analytics workflow, from data cleaning and SQL analysis to statistical evaluation, dashboard development and business recommendations.*

