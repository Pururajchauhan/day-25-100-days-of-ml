"""
Day 25: Pandas String Operations
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

import pandas as pd

df = pd.DataFrame({
    "city": ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai", "Delhi", "Pune"],
    "sales": [120, 200, 90, 150, 175, 210, 130],
    "orders": [12, 20, 9, 15, 18, 22, 11],
})
df["avg_order_value"] = (df["sales"] / df["orders"]).round(2)

print("Topic: Pandas String Operations")
print(df)
print("\nTotal sales by city:")
print(df.groupby("city")["sales"].sum().sort_values(ascending=False))
print("\nRows with sales >= 150:")
print(df[df["sales"] >= 150])
