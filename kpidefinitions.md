# KPI Definitions & Business Logic

## 1. Monthly Recurring Revenue (MRR)
**Formula**: `SUM(Revenue) WHERE Order_Date within trailing 30 days, grouped by month`

**Business Meaning**: Normalized revenue trend excluding one-time spikes. Smooths seasonal noise to reveal true growth trajectory.

**Target/Threshold**: 
- Green: >5% month-over-month growth
- Yellow: 0-5% growth
- Red: Negative growth

---

## 2. Customer Acquisition Cost (CAC)
**Formula**: `Total Marketing Spend / Number of New Customers Acquired in Period`

**Business Meaning**: Efficiency of marketing investment. Rising CAC with flat revenue signals channel fatigue or audience saturation.

**Target/Threshold**:
- Green: < \$25 per customer
- Yellow: \$25-40
- Red: > \$40

---

## 3. Customer Lifetime Value (CLV)
**Formula**: `(Average Order Value × Purchase Frequency) × Average Customer Lifespan (months)`

**Business Meaning**: Predictive value of customer relationship. CLV:CAC ratio determines sustainable growth.

**Target/Threshold**:
- Green: CLV / CAC > 3:1
- Yellow: 2:1 to 3:1
- Red: < 2:1

---

## 4. Repeat Purchase Rate (RPR)
**Formula**: `Count(Customers with 2+ orders) / Count(All Customers) × 100`

**Business Meaning**: Proxy for product-market fit and satisfaction. Low RPR = leaky bucket despite acquisition.

**Target/Threshold**:
- Green: >35%
- Yellow: 20-35%
- Red: <20%

---

## 5. Funnel Conversion Rate
**Formula**: `Stage_N_Count / Stage_1_Count × 100` (per stage); overall `Purchase / Visit × 100`

**Business Meaning**: Step-by-step diagnosis of where prospects disengage. Enables surgical UX and marketing fixes.

**Target/Threshold** (overall Visit→Purchase):
- Green: >4%
- Yellow: 2-4%
- Red: <2%
