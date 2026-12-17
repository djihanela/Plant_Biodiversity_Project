# Plant Biodiversity Project
# Steps 3 to 6: import, clean, analyse, visualise

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------
# Step 3: Import data
# ---------------------------------------------------
df = pd.read_excel("data/plants_tp1-0.xlsx")

print("First 5 rows:")
print(df.head())

print("Dataset shape:", df.shape)
print("Column names:", list(df.columns))
df.info()

# ---------------------------------------------------
# Step 4: Data cleaning
# ---------------------------------------------------
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Duplicates
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()

# Remove rows where Biomass is missing
df = df.dropna(subset=["Biomass"])

# Fill other missing numeric values with the median
for col in ["Rainfall", "Height", "Leaf_area"]:
    df[col] = df[col].fillna(df[col].median())

# Outliers (IQR method)
num_cols = ["Temperature", "Rainfall", "Height", "Leaf_area", "Biomass"]
for col in num_cols:
    q1, q3 = df[col].quantile(0.25), df[col].quantile(0.75)
    iqr = q3 - q1
    n_out = ((df[col] < q1 - 1.5 * iqr) | (df[col] > q3 + 1.5 * iqr)).sum()
    print(col, "outliers:", n_out)

print("\nShape after cleaning:", df.shape)
print("Missing values after cleaning:")
print(df.isnull().sum())

# ---------------------------------------------------
# Step 5: Analysis
# ---------------------------------------------------
print("\nDescriptive statistics:")
print(df.describe())

mean_by_species = df.groupby("Species")["Biomass"].mean()
mean_by_site = df.groupby("Site")["Biomass"].mean()

print("\nMean biomass by species:")
print(mean_by_species)

print("\nMean biomass by site:")
print(mean_by_site)

print("\nCorrelations:")
print("Leaf_area vs Biomass:", np.corrcoef(df["Leaf_area"], df["Biomass"])[0, 1])
print("Temperature vs Height:", np.corrcoef(df["Temperature"], df["Height"])[0, 1])
print("Rainfall vs Biomass:", np.corrcoef(df["Rainfall"], df["Biomass"])[0, 1])

# Save results in results/
mean_by_species.to_csv("results/mean_biomass_by_species.csv")
mean_by_site.to_csv("results/mean_biomass_by_site.csv")
df.to_csv("results/clean_data.csv", index=False)

# ---------------------------------------------------
# Step 6: Visualisation (saved in figures/)
# ---------------------------------------------------
# Figure 1: Leaf area vs Biomass
plt.figure()
plt.scatter(df["Leaf_area"], df["Biomass"])
plt.xlabel("Leaf area")
plt.ylabel("Biomass")
plt.title("Leaf area vs Biomass")
plt.savefig("figures/biomasse_surface.png")
plt.close()

# Figure 2: Mean biomass by species
plt.figure()
mean_by_species.plot(kind="bar")
plt.ylabel("Mean biomass")
plt.title("Mean biomass by species")
plt.tight_layout()
plt.savefig("figures/biomasse_espece.png")
plt.close()

print("\nFigures and results saved.")