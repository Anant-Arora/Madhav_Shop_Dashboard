"""Basket and customer analytics. Synthetic examples never use the financial CSV."""
from collections import Counter
from itertools import combinations
from random import Random
import pandas as pd


def demo():
    rng = Random(42)
    rows = []
    products = ["Printer", "Paper", "Desk", "Chair", "T-shirt", "Scarf", "Notebook", "Lamp"]
    prices = [7200, 320, 5100, 2900, 600, 390, 120, 1200]
    for number in range(1800):
        date = pd.Timestamp("2025-01-01") + pd.Timedelta(days=rng.randrange(365))
        customer = f"C{int(500*rng.random()**1.5):04}"
        items = set(rng.sample(range(len(products)), rng.randint(1,3)))
        for item, paired in [(0,1), (2,3)]:
            if item in items and rng.random() < .65:
                items.add(paired)
        for item in sorted(items):
            rows.append([str(number),customer,date,products[item],rng.randint(1,3),prices[item]])
    return pd.DataFrame(rows, columns="order_id customer_id date product quantity unit_price".split())


def validate(df):
    cols = "order_id customer_id date product quantity unit_price".split()
    data = df[cols].copy()
    if data.empty or data.isna().any().any():
        raise ValueError("Missing line values")
    for key in ["order_id", "customer_id", "product"]:
        data[key] = data[key].astype(str).str.strip()
        if data[key].eq("").any():
            raise ValueError("Empty identifier or product")
    data["date"] = pd.to_datetime(data.date, format="%Y-%m-%d", errors="raise")
    for col in ["quantity", "unit_price"]:
        values = pd.to_numeric(data[col], errors="raise")
        if not values.between(0, 10**7, inclusive="right").all():
            raise ValueError("Expected positive quantities and prices")
        data[col] = values
    if (data.quantity % 1 != 0).any() or data.duplicated(["order_id","product"]).any():
        raise ValueError("Consolidate each product to one integer quantity per order")
    if (data.groupby("order_id")[["customer_id","date"]].nunique() > 1).any().any():
        raise ValueError("Orders must have a single date and customer")
    data["amount"] = data.quantity.astype(float) * data.unit_price
    return data


def rules(data):
    singles, pairs = Counter(), Counter()
    groups = data.groupby("order_id")
    for _, lines in groups:
        products = sorted(set(lines["product"]))
        if len(products) > 100:
            raise ValueError("Basket exceeds 100 distinct products")
        singles.update(products)
        pairs.update(combinations(products, 2))
    output = []
    for (a,b), count in pairs.items():
        if count < 5:
            continue
        for left,right in [(a,b),(b,a)]:
            output.append([left,right,count,round(count/len(groups)*100,2),
                           round(count/singles[left]*100,2),
                           round(count*len(groups)/(singles[left]*singles[right]),3)])
    return sorted(output, key=lambda r: (-r[-1],-r[2],r[0],r[1]))[:12]


def analyze(path):
    data = validate(demo() if path is None else pd.read_csv(path, dtype=str))
    people = data.groupby("customer_id").agg(last=("date","max"), frequency=("order_id","nunique"),
                                              monetary=("amount","sum"))
    people["recency"] = (data.date.max() - people["last"]).dt.days
    people["segment"] = "Repeat"
    people.loc[people.frequency == 1, "segment"] = "Single purchase"
    people.loc[(people.frequency >= 3) & (people.monetary >= people.monetary.quantile(.75)), "segment"] = "High value"
    people.loc[people.recency > 90, "segment"] = "Inactive"
    segments = people.groupby("segment").agg(customers=("last","size"), days=("recency","median"),
                                             orders=("frequency","mean"), spend=("monetary","sum"))
    month = data.date.dt.to_period("M")
    first = month.groupby(data.customer_id).transform("min")
    cohort = []
    for m in sorted(first.unique()):
        group = first == m
        count = data.loc[group, "customer_id"].nunique()
        retention = [round(100*data.loc[group & (month == m+k),"customer_id"].nunique()/count,1)
                     if m+k <= month.max() else "—" for k in (1,2,3)]
        cohort.append([str(m),count,*retention])
    orders = data.order_id.nunique()
    return dict(title="E-commerce intelligence", color="#923f21",
                label="MADHAV   /   "+("Synthetic orders" if path is None else "Imported orders"),
                subtitle=f"Order activity through {data.date.max().date()} · Recency, frequency and monetary value by segment.",
                cards=[["Orders",f"{orders:,}"],["Customers",f"{len(people):,}"],
                       ["Repeat buyers",f"{(people.frequency>1).mean():.1%}"],
                       ["Mean order · INR",f"{data.amount.sum()/orders:,.0f}"]],
                charts=[["Customer segments","Distinct buyers · inactive takes priority",
                         [[s,int(r.customers)] for s,r in segments.iterrows()]],
                        ["Top products","Gross sales · INR",[[str(p),round(v,2)] for p,v in
                         data.groupby("product").amount.sum().nlargest(6).items()]]],
                tables=[["Basket rules",["Product","Also bought","Orders","Support %","Confidence %","Lift"],rules(data)],
                        ["Customer cohorts",["First month","Customers","M+1 %","M+2 %","M+3 %"],cohort],
                        ["RFM segments",["Segment","Buyers","Median days","Mean orders","Sales (INR)"],
                         [[s,int(r.customers),float(r.days),round(r.orders,2),round(r.spend,2)] for s,r in segments.iterrows()]]],
                note=("Synthetic demonstration. Pairings are deliberately simulated. " if path is None else "Imported data. ")+
                     "Lift measures co-occurrence. A dash indicates a future cohort month.")
