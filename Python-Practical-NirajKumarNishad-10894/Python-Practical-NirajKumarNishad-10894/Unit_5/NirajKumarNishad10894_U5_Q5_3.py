# Name: Niraj Kumar Nishad
# Roll Number (ERP): 10894
# Unit: 5
# Question Number: 5.3

import pandas as pd
import matplotlib.pyplot as plt

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
df = pd.DataFrame({
    "Month": months,
    "Revenue": [120,135,128,150,162,170,168,185,192,205,218,230],
    "Expenses": [82,88,91,96,101,110,108,117,120,129,135,142],
    "Ad_Spend": [12,15,13,18,20,22,19,25,27,29,31,34],
    "Profit": [38,47,37,54,61,60,60,68,72,76,83,88]
})
category_sales = pd.Series({"Electronics": 420, "Clothing": 310, "Home": 260, "Books": 180})
order_values = [250,300,180,420,510,275,330,190,620,410,290,350,470,220,390,560,315,280,450,370]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Executive Business Analytics Dashboard", fontsize=16)

axes[0,0].plot(df["Month"], df["Revenue"], marker="o", label="Revenue")
axes[0,0].plot(df["Month"], df["Expenses"], marker="s", label="Expenses")
axes[0,0].set_title("Monthly Revenue vs Expenses")
axes[0,0].set_ylabel("Amount (thousands)")
axes[0,0].legend()
axes[0,0].grid(True, alpha=0.3)

axes[0,1].scatter(df["Ad_Spend"], df["Profit"], label="Monthly data")
axes[0,1].set_title("Advertising Spend vs Profit")
axes[0,1].set_xlabel("Ad spend (thousands)")
axes[0,1].set_ylabel("Profit (thousands)")
axes[0,1].legend()
axes[0,1].grid(True, alpha=0.3)

axes[1,0].bar(category_sales.index, category_sales.values, label="Sales")
axes[1,0].set_title("Category-wise Sales")
axes[1,0].set_ylabel("Sales (thousands)")
axes[1,0].tick_params(axis="x", rotation=15)
axes[1,0].legend()
axes[1,0].grid(axis="y", alpha=0.3)

axes[1,1].hist(order_values, bins=8, edgecolor="black", label="Order values")
axes[1,1].set_title("Order Value Distribution")
axes[1,1].set_xlabel("Order value")
axes[1,1].set_ylabel("Frequency")
axes[1,1].legend()
axes[1,1].grid(axis="y", alpha=0.3)

fig.tight_layout()
fig.savefig("dashboard.png", dpi=300)
print(df)
print("Saved dashboard.png")
