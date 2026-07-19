# E-Commerce Sales Performance & Customer Retention Analytics

## Project Title
E-Commerce Sales Performance & Customer Retention Dashboard

## Business Problem
An online retail business is experiencing flat revenue growth and rising customer acquisition costs. Leadership needs visibility into:
- Which customer segments drive the most value
- Where prospects drop off in the purchase funnel
- How well existing customers are retained over time
- Which products and regions underperform

Without this, marketing spend is inefficient and retention strategies are reactive.

## Dataset Overview
- **Source**: Simulated e-commerce transaction data (synthetic, shareable)
- **Time Period**: January 2023 – June 2024
- **Records**: ~45,000 transactions, 12,000 unique customers
- **Key Tables**: Orders, Customers, Products, Returns

## KPIs Chosen
| KPI | Purpose |
|---|---|
| Monthly Recurring Revenue (MRR) | Track predictable revenue trend |
| Customer Acquisition Cost (CAC) | Measure marketing efficiency |
| Customer Lifetime Value (CLV) | Identify high-value segment potential |
| Repeat Purchase Rate | Gauge loyalty and retention health |
| Funnel Conversion Rate | Diagnose purchase journey leaks |

See [kpidefinitions.md](https://kpidefinitions.md) for full formulas and thresholds.

## Deep-Dive Method
**Cohort & Funnel Analysis**
- Cohort retention by first-purchase month
- Funnel stages: Visit → Product Page → Add to Cart → Checkout → Purchase
- RFM segmentation (Recency, Frequency, Monetary) for customer tiering

## Key Insights
1. **Retention cliff at Month 3**: 60% of customers never return after 90 days; targeted win-back campaigns at Day 60-75 could recover 15% of this group.
2. **Funnel leakage at Add-to-Cart**: 68% of engaged visitors abandon here; simplifying checkout flow and adding guest checkout could lift conversion 12%.
3. **Top 10% by RFM generate 45% of revenue**: This "Champions" segment justifies a dedicated loyalty program.
4. **Mobile converts 40% lower than desktop**: Mobile experience improvements are highest-impact UX priority.
5. **Seasonal spike ignored**: Q4 campaigns are 2x effective but inventory planning lags, causing stockouts.

## Dashboard Preview
![Overview](dashboardscreenshots/overview.png)
![Funnel](dashboardscreenshots/funnel.png)
![Segmentation](dashboardscreenshots/segmentation.png)

## Dashboard Link
[Live Tableau Dashboard](https://public.tableau.com/views/ECOMMERCE_ANALYTICS_DEMO)

## Tools Used
| Purpose | Tool |
|---|---|
| Data Cleaning | Python (pandas, numpy) |
| Analysis | Jupyter, matplotlib, seaborn |
| Dashboard | Tableau Public |
| Version Control | Git, GitHub |

## How to Reproduce
1. Clone repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run cleaning: `python datacleaning.py`
4. Open `deepdivereport.ipynb` in Jupyter
5. Replace data source in Tableau with `data/processed/cleaneddata.csv` if rebuilding
