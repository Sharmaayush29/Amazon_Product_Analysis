import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("amazon.csv")

# Data Cleaning
df_clean = df.dropna()

# Convert rating to numeric
df_clean['rating'] = pd.to_numeric(
    df_clean['rating'],
    errors='coerce'
)

# Dataset Summary
print("Rows and Columns:", df.shape)
print("Missing Values:")
print(df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())

# Descriptive Statistics
print(df_clean['rating'].describe())

# Histogram
plt.figure(figsize=(8,5))
plt.hist(df_clean['rating'], bins=10)
plt.title("Distribution of Product Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()