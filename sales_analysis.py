
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile", "Tablet"],
    "Sales": [50000, 20000, 15000, 55000, 25000, 18000],
    "Quantity": [2, 5, 3, 2, 4, 2]
}

df = pd.DataFrame(data)

print("SALES DATA")
print(df)


# CALCULATED TOATAL REVENUE

df["Revenue"] = df["Sales"] * df["Quantity"]

print("\nSALES WITH REVENUE")
print(df)



total_revenue = df["Revenue"].sum()

print("\nTOTAL BUSINESS REVENUE")
print("Rs.", total_revenue)


# PRODUCT WISE REVENUE ANALYSIS 


product_revenue = df.groupby("Product")["Revenue"].sum()

print("\nPRODUCT-WISE REVENUE")
print(product_revenue)


# BEST SELLING PRODUCT


product_quantity = df.groupby("Product")["Quantity"].sum()

print("\nPRODUCT-WISE QUANTITY SOLD")
print(product_quantity)

best_selling = product_quantity.idxmax()

print("\nBEST SELLING PRODUCT:")
print(best_selling)


# VISUALISE PRODUCT REVENUE


product_revenue.plot(kind="bar")

plt.title("Product-wise Revenue Analysis")
plt.xlabel("Product")
plt.ylabel("Revenue (Rs.)")

plt.show()


# CALCULATE AVERAGE REVENUE


average_revenue = product_revenue.mean()

print("\nAVERAGE REVENUE PER PRODUCT")
print("Rs.", average_revenue)


#HIGHEST REVENUE


highest_revenue_product = product_revenue.idxmax()

print("\nHIGHEST REVENUE PRODUCT")
print(highest_revenue_product)


#BUSINESS INSIGHTS
 

print("\n===== BUSINESS INSIGHTS =====")

print("Total Revenue: Rs.", total_revenue)

print("Highest Revenue Product:", highest_revenue_product)

print("Best Selling Product:", best_selling)

print("Average Revenue:", round(average_revenue, 2))

print("\nAnalysis Completed Successfully!")
