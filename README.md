<div align="center">

# Madhav · E-commerce intelligence

Explore customer segments, repeat purchases and product pairings in a reproducible order-level demo.

![Python](https://img.shields.io/badge/Python-103350?style=flat-square) ![RFM](https://img.shields.io/badge/RFM-007F83?style=flat-square) ![Cohort retention](https://img.shields.io/badge/Cohort%20retention-4656A0?style=flat-square) ![Basket analysis](https://img.shields.io/badge/Basket%20analysis-30566A?style=flat-square)

</div>

[Report source](report/index.html) · [Metrics JSON](report/metrics.json) · [Reproduce](#reproduce) · [Power BI archive](#power-bi-archive)

![Dashboard generated from the included analysis](report/preview.png)

## Results · synthetic orders

The included generator produces **1,800 orders from 473 customers**. About **86.5%** placed multiple orders. These are simulated results. The original Madhav quarterly exports are preserved below.

| Segment | Buyers | Assignment rule |
|---|---:|---|
| Inactive | 176 | More than 90 days since last order, overriding other rules |
| High value | 99 | Active, at least three orders and spend at or above the overall 75th percentile |
| Repeat | 178 | Other active buyers with multiple orders |
| Single purchase | 20 | Remaining active buyers |

```mermaid
flowchart LR
 A[Seeded demo or CSV] --> B[Validate order lines]
 B --> C[Customer RFM]
 B --> D[Monthly cohorts]
 B --> E[Distinct baskets]
 E --> F[Support confidence lift]
```

### Reading the results

- **RFM** measures days since last purchase at the dataset cutoff, distinct orders and gross sales per customer.
- **Retention** measures the share of a first-purchase cohort buying again in each of the following three months. Future months show a dash. Partial months may understate activity.
- **Basket analysis** counts each pair once per order. Support measures the share of all orders containing both products. Confidence measures the share of orders with the first product that also contain the second. Lift divides confidence by the second product's overall frequency.
- The report displays up to 12 directional rules with at least five shared orders. Paper and printer appeared together 318 times with lift 1.941. The generator deliberately introduces this relationship.

### Bring your own order lines

```bash
python -m analytics --source /path/to/orders.csv --output local-report
```

```csv
order_id,customer_id,date,product,quantity,unit_price
A01,C01,2025-01-04,Notebook,2,120
A01,C01,2025-01-04,Paper,1,320
A02,C01,2025-02-09,Paper,2,320
```

Use pseudonymous customer IDs, ISO dates, positive integer quantities and positive INR prices. Consolidate each product to one line per order. Each order must have one buyer and date. Baskets are capped at 100 distinct products. Exclude returns and refunds. Gross sales omit taxes, shipping and discounts unless reflected in price. Keep private inputs outside the repository.

## Reproduce

Download the repository and open **report/index.html** in a browser for the interactive tables. The report is self-contained. To regenerate it, use Python 3.12 from the repository root.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python -m analytics
```

On Windows PowerShell activate with `.venv\\Scripts\\Activate.ps1`. Use `--output local-report` to preserve the committed results.

| File | Role |
|---|---|
| [analytics/model.py](analytics/model.py) | Validation, calculations and aggregate output |
| [analytics/__main__.py](analytics/__main__.py) | Command-line report builder |
| [analytics/dashboard.html](analytics/dashboard.html) | Responsive Jinja template with local table controls |
| [test_analysis.py](test_analysis.py) | Basket math, segmentation totals and invalid orders |
| [GitHub Actions](.github/workflows/checks.yml) | Run tests and upload a rebuilt report on pushes and pull requests |

## Power BI archive

<details>
<summary>Original dashboards, source notes and interpretation</summary>

[Annual overview](Madhav%20Shop%20Final.pdf) · [Quarterly gallery](#quarterly-gallery) · [Source notes](#source-notes)

## Quarterly gallery

| [Q1 · January–March](Madhav%20Shop%20qtr%201.pdf) | [Q2 · April–June](Madhav%20Shop%20qtr%202.pdf) |
|---|---|
| ![Quater 1](https://github.com/user-attachments/assets/5a326e17-2622-4b62-bbe6-5d28029ac32f) | ![Quater 2](https://github.com/user-attachments/assets/934620f5-75bb-4c7d-b1e9-0ed794876a3b) |
| January led sales. Cash on delivery accounted for 43.5% of payments. | April led profit, while May recorded a loss. Clothing contributed about 60% of sales. |

| [Q3 · July–September](Madhav%20Shop%20qtr%203.pdf) | [Q4 · October–December](Madhav%20Shop%20qtr%204.pdf) |
|---|---|
| ![Quater 3](https://github.com/user-attachments/assets/91fbfcd2-9714-43c8-b990-15ae5847b3e3) | ![Quater 4](https://github.com/user-attachments/assets/76209049-66cd-4de8-9f72-8618cbe66d75) |
| August led profit. Bookcases were the most profitable subcategory. | November led profit. Clothing represented 65.52% of quantity sold. |

## Analytical guide

| Dimension | Measure | Interpretation |
|---|---|---|
| Month | Profit | Compare loss months with adjacent periods and the same category mix. |
| State | Sales amount | Identify geographic concentration before comparing category performance. |
| Payment mode | Share of payments | Check whether the chart counts orders, transactions or line items. |
| Category | Quantity share | Separate units sold from revenue contribution. |

The Q2 sales share and Q4 quantity share have different denominators. They cannot establish a change in market share.

## Rebuilding the model

```mermaid
flowchart LR
  D[Calendar] --> F[Order lines]
  P[Products] --> F
  G[Geography] --> F
  F --> Q[Quarter comparisons]
```

This is a proposed model for a rebuild. Start with a unique order-line key. Connect calendar, product and geography dimensions using one-to-many relationships. Count distinct orders for payment mix when the payment mode belongs to the whole order.

## Source notes

The five linked PDFs preserve the overview and four quarters. The original Power BI model and order-level source are absent. [Financial Analytics data.csv](Financial%20Analytics%20data.csv) contains company market capitalization and quarterly sales. It cannot reproduce the shop reports. The observations here come from the original report notes.

</details>
