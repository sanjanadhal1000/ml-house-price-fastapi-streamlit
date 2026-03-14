import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/house_prices.csv")

# Select only numeric columns
numeric_df = df.select_dtypes(include=['number'])

# Correlation heatmap
plt.figure(figsize=(8,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Feature Correlation")
plt.show()

# Price distribution
plt.figure(figsize=(6,4))
sns.histplot(df["Price"], bins=30, kde=True)
plt.title("Price Distribution")
plt.show()

# Area vs price
plt.figure(figsize=(6,4))
sns.scatterplot(x=df["Area"], y=df["Price"])
plt.title("Area vs Price")
plt.show()