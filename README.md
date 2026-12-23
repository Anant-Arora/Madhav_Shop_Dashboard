<div align="center">

# Madhav Shop · Quarterly performance

Track sales mix, payment preferences and monthly profitability across four quarters.

![Power BI](https://img.shields.io/badge/Power%20BI-103350?style=flat-square) ![E-commerce](https://img.shields.io/badge/E--commerce-007F83?style=flat-square) ![Quarterly analysis](https://img.shields.io/badge/Quarterly%20analysis-4656A0?style=flat-square)

</div>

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
