"""
PLAN.md analysis: What is the biggest difference between the species of flowers?

Steps (from PLAN.md):
  1. Load the iris data set
  2. Group by species via the mean
  3. Compare the numbers and answer the question
"""

import pandas as pd

# --- Step 1: load the data set -------------------------------------------
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
df = pd.read_csv(url)

'''print("Rows, columns:", df.shape)
print("Species:", list(df["species"].unique()))
print()'''

# --- Step 2: group by species via the mean -------------------------------
# numeric_only=True automatically uses just the measurement columns.
means = df.groupby("species").mean(numeric_only=True)
print("Average (mean) of each measurement, per species (cm):")
print(means.round(2))
print()

# --- Step 3: compare the numbers -----------------------------------------
# For each measurement, how far apart are the species?
# Spread = (largest species mean - smallest species mean).
spread = (means.max() - means.min()).sort_values(ascending=False)

print("How far apart the species are on each measurement")
print("(biggest species average minus smallest species average, in cm):")
print(spread.round(2))
print()

biggest = spread.index[0]
hi_species = means[biggest].idxmax()
lo_species = means[biggest].idxmin()
hi_val = means[biggest].max()
lo_val = means[biggest].min()

print("=" * 60)
print("ANSWER")
print("=" * 60)
print(f"The biggest difference between the species is in: {biggest}")
print(f"  {hi_species} averages {hi_val:.2f} cm  (the largest)")
print(f"  {lo_species} averages {lo_val:.2f} cm  (the smallest)")
print(f"  a gap of {hi_val - lo_val:.2f} cm")
