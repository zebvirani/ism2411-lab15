import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])


#1. I think someone seing these graphs for the first time would be able to state key findings because the information and the labels on each axis are clear.
# 2. q1: the south region drove $605,454.95 in revenue, which was 28.61% above the average regional revenue(North + South + East + Westt of 470,758.98)
#q2: december drove the monthly highest revenue, which was 26.48% above the average of 157,883.43
#q3: the mean order value was 406.32 compared toa  median value of 144.99. This shows a skew to the right with large orders.
#3. The hardest part of this lab was knowing when to use which function when and using the correct categories from the data.
#exercise 1
region_revenue = df.groupby("region")["revenue"].sum().reset_index()

region_revenue = region_revenue.sort_values("revenue", ascending=False)
print(region_revenue)

plt.figure(figsize=(8, 5))
sns.barplot(data=region_revenue,x="region", y="revenue",color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top = region_revenue.iloc[0]

print(f"Top region: {top['region']} with ${top['revenue']:,.2f}")

#exercise 2
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="green")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.idxmax()
average = monthly_revenue.mean()

percent_above = ((monthly_revenue.max() - average) / average) * 100

print("Peak month:", peak_month)
print(f"Average monthly revenue: ${average:,.2f}")
print(f"Percentage above average: {percent_above:.2f}%")

#exercise  3
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="orange", edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print(f"Median order size: ${df['revenue'].median():,.2f}")
print(f"Mean order size: ${df['revenue'].mean():,.2f}")
print(f"Skewness: {df['revenue'].skew():.2f}")

#exercise 4
#top 5 product categories that generate the most money?
product_revenue = df.groupby("product_category")["revenue"].sum()
top_products = product_revenue.sort_values(ascending=False).head(5)
print(top_products)

#chosing a bar chart so its easy to compare revenues and names
plt.figure(figsize=(9, 5))
plt.bar(top_products.index, top_products.values, color="purple")

plt.title("Top Five Product Categories by Revenue")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

#exercise 5
# replaced exercise 1 with sns.barplot(data=region_revenue,x="region", y="revenue",color="steelblue")
# one difference is a softer kind of oclor and makes it looked polished

#exercise 6
region_summary = df.groupby("region").agg(total_revenue=("revenue", "sum"),order_count=("revenue", "size"))
region_summary["average_order_value"] = (region_summary["total_revenue"] / region_summary["order_count"])
print(region_summary)

print("Region with most orders:",region_summary["order_count"].idxmax())

print("Region with highest average order value:", region_summary["average_order_value"].idxmax())

# THe south has the most orders and the North has the highest avg order value.

