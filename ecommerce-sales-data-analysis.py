import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\admin\Desktop\Practice Coding\Machine Learning\Pandas\E-Commerce Sales Data Analysis/ecommerce-sales-data-analysis.csv")

# Task 1 : Fill Missing Rating , Cities , Any Other Values
df["Rating"] = df["Rating"].fillna(df["Rating"].mean())
df["City"] = df["City"].fillna("Unknown City")
print(f"Task 1 : \n{df}\n")

# # Task 2 : New Column Creation - Order Size
df.insert(9 , "Order Size" , np.where(df["Revenue"] >= 3000, "High", np.where(df["Revenue"] >= 1000, "Medium", "Low")))
print(f"Task 2 : \n{df}\n")

# Task 3 : Report Making
# 1. City + Total Revenue :
total_revenue = df.groupby("City")["Revenue"].sum()
print(f"Task 3 R1 : \n{total_revenue}\n")

# 2. Category + Average Revenue :
avg_revenue_per_category = df.groupby("Category")["Revenue"].mean()
print(f"Task 3 R2 : \n{avg_revenue_per_category}\n")

# 3. Top 5 Selling Products :
top_5_selling_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5)
print(f"Task 3 R3 : \n{top_5_selling_products}\n")

# 4. Highest Spending Customer :
highest_customer = df.groupby("Customer")["Revenue"].sum().idxmax()
print(f"Task 3 R4 : \n{highest_customer}\n")

# 5. Highest Revenue City :
highest_revenue_city = df.groupby("City")["Revenue"].sum().idxmax()
print(f"Task 3 R5 : \n{highest_revenue_city}\n")

# 6. Sort all Orders by Revenue : 
df.sort_values(by = "Revenue" , ascending = True , inplace = True)
print(f"Task 3 R6 : \n{df.head()}\n") # Printed only top 5

# 7. Average Rating of every category.
avg_rating = df.groupby("Category")["Rating"].mean()
print(f"Task 3 R7 : \n{avg_rating}\n")

# 8. Find all orders having -> Revenue > 2500 | Rating > 4
condition_based = df[(df["Revenue"] > 2500) & (df["Rating"] > 4)]
print(f"Task 3 R8 : \n{condition_based}\n")