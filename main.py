import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

df = pd.read_csv("Walmart_Sales.csv")

print("="*50)
print("FIRST 5 ROWS")
print("="*50)
print(df.head())
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nHoliday Flag Counts:")
print(df["Holiday_Flag"].value_counts())
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
df.hist(figsize=(12, 10), bins=20)
plt.suptitle("Histogram of Numerical Features")
plt.tight_layout()
plt.show()
numerical_cols = [
    "Weekly_Sales",
    "Temperature",
    "Fuel_Price",
    "CPI",
    "Unemployment"
]

for col in numerical_cols:
    plt.figure(figsize=(8,4))
    sns.boxplot(x=df[col])
    plt.title(f"Boxplot - {col}")
    plt.show()
plt.figure(figsize=(8,6))
sns.scatterplot(
    data=df,
    x="Temperature",
    y="Weekly_Sales"
)
plt.title("Temperature vs Weekly Sales")
plt.show()
pairplot_cols = [
    "Weekly_Sales",
    "Temperature",
    "Fuel_Price",
    "CPI",
    "Unemployment"
]

sns.pairplot(df[pairplot_cols])
plt.show()
corr_matrix = df.select_dtypes(include=np.number).corr()

plt.figure(figsize=(8,6))
sns.heatmap(
    corr_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Correlation Heatmap")
plt.show()
plt.figure(figsize=(8,5))
sns.histplot(df["Weekly_Sales"], kde=True)
plt.title("Weekly Sales Distribution")
plt.xlabel("Weekly Sales")
plt.show()
plt.figure(figsize=(8,5))
sns.boxplot(
    data=df,
    x="Holiday_Flag",
    y="Weekly_Sales"
)
plt.title("Holiday vs Weekly Sales")
plt.show()

top_stores = (
    df.groupby("Store")["Weekly_Sales"]
      .mean()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10,5))
top_stores.plot(kind="bar")
plt.title("Top 10 Stores by Average Weekly Sales")
plt.ylabel("Average Sales")
plt.show()

print("\nEDA Completed Successfully!")
