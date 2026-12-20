
# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 5
# Question: Q5.1
# Program: End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

# Step 1: Create sales dataset
data = {
    "Order_ID": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115
    ],

    "Date": [
        "2026-12-01", "2026-12-02", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-06",
        "2026-12-07", "2026-12-08", "2026-12-09",
        "2026-12-10", "2026-12-11", "2026-12-12",
        "2026-12-13", "2026-12-14", "2026-12-15"
    ],

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],

    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile", "Jeans",
        "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
        "Shirt", "Rice", "Mobile", "Jeans", "Wheat"
    ],

    "Units_Sold": [
        5, 10, 20, 8, np.nan,
        15, 6, 12, 25, 5,
        10, np.nan, 7, 14, 18
    ],

    "Unit_Price": [
        50000, 800, 60, 15000, 1200,
        45, np.nan, 2000, 50, 50000,
        800, 60, 15000, 1200, 45
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("\n===== ORIGINAL DATA =====")
print(df)

# Step 2: Remove duplicate rows
df = df.drop_duplicates()

print("\n===== AFTER REMOVING DUPLICATES =====")
print(df)

# Step 3: Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Step 4: Calculate total sales using Series arithmetic
df["Total_Sales"] = (
    df["Units_Sold"] * df["Unit_Price"]
)

print("\n===== CLEANED DATA =====")
print(df)

# Step 5: Use loc
print("\n===== LOC FILTER =====")
print(df.loc[df["Region"] == "North"])

# Step 6: Use iloc
print("\n===== ILOC FILTER =====")
print(df.iloc[0:5, 0:4])

# Step 7: Region-wise aggregation
print("\n===== REGION-WISE SUMMARY =====")
region_summary = df.groupby("Region").agg({
    "Total_Sales": ["sum", "mean", "count"]
})

print(region_summary)

# Step 8: Category-wise aggregation
print("\n===== CATEGORY-WISE SUMMARY =====")
category_summary = df.groupby("Category").agg({
    "Total_Sales": ["sum", "mean", "count"]
})

print(category_summary)

# Step 9: Statistical description
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

# Step 10: Save cleaned dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Sales Data Analysis Completed!")
