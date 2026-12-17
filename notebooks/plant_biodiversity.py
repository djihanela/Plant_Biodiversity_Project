print("Welcome to Plant Biodiversity Project")

plant_name = "Rose"

print("Plant name:", plant_name)
import pandas as pd

# Read Excel file
df = pd.read_excel("plants_tp1-0.xlsx")

# Display first 5 rows
print(df.head())
# Dataset information

print("Dataset shape:")
print(df.shape)

print("Column names:")
print(df.columns)

print("Dataset information:")
print(df.info())
# Step 4: Data cleaning

# 1. Missing values
print("Missing values:")
print(df.isnull().sum())

# 2. Duplicates
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()

# 3. Remove rows where Biomass is missing (as in the TP)
df = df.dropna(subset=["Biomass"])

# 4. Fill other missing numeric values with the median
for col in ["Rainfall", "Height", "Leaf_area"]:
    df[col] = df[col].fillna(df[col].median())

# 5. Outliers (IQR method)
num_cols = ["Temperature", "Rainfall", "Height", "Leaf_area", "Biomass"]
for col in num_cols:
    q1, q3 = df[col].quantile(0.25), df[col].quantile(0.75)
    iqr = q3 - q1
    n_out = ((df[col] < q1 - 1.5 * iqr) | (df[col] > q3 + 1.5 * iqr)).sum()
    print(col, "outliers:", n_out)

print("Shape after cleaning:", df.shape)
print(df.isnull().sum())
# Step 5: Analysis
import numpy as np

print(df.describe())

print("Mean biomass by species:")
print(df.groupby("Species")["Biomass"].mean())

print("Mean biomass by site:")
print(df.groupby("Site")["Biomass"].mean())

print("Leaf_area vs Biomass:", np.corrcoef(df["Leaf_area"], df["Biomass"])[0, 1])