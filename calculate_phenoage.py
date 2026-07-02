import pandas as pd
import numpy as np

# Load the cleaned dataset
df = pd.read_csv("clean_dataset.csv")

# Filter to adults only (PhenoAge was validated on adults, not children)
df = df[df["age"] >= 18].copy()
print(f"Adults only: {df.shape}")

# --- Unit conversions needed for the PhenoAge formula ---
# NHANES gives albumin in g/dL -> formula needs g/L
df["albumin_gL"] = df["albumin"] * 10

# NHANES gives creatinine in mg/dL -> formula needs umol/L
df["creatinine_umolL"] = df["creatinine"] * 88.401

# NHANES gives glucose in mg/dL -> formula needs mmol/L
df["glucose_mmolL"] = df["glucose"] * 0.0555

# --- PhenoAge formula (Levine et al., 2018, corrected 2019) ---
xb = (
    -19.9067
    + (df["albumin_gL"] * -0.0336)
    + (df["creatinine_umolL"] * 0.0095)
    + (df["glucose_mmolL"] * 0.1953)
    + (np.log(df["crp"]) * 0.0954)
    + (df["lymphocyte_pct"] * -0.0120)
    + (df["mcv"] * 0.0268)
    + (df["rdw"] * 0.3306)
    + (df["alk_phosphatase"] * 0.00188)
    + (df["wbc"] * 0.0554)
    + (df["age"] * 0.0804)
)

# Convert the linear combination into a mortality score, then into "PhenoAge" years
M = 1 - np.exp((-1.51714 * np.exp(xb)) / 0.0076927)

df["phenoage"] = 141.50225 + (np.log(-0.00553 * np.log(1 - M)) / 0.09165)

# Calculate the gap between biological and chronological age
df["age_gap"] = df["phenoage"] - df["age"]

print("\nPreview of results:")
print(df[["SEQN", "age", "phenoage", "age_gap"]].head(10))

# Check for any infinite or invalid results (can happen with extreme outlier biomarkers)
n_infinite = np.isinf(df["phenoage"]).sum()
n_nan = df["phenoage"].isna().sum()
print(f"\nRows with infinite phenoage: {n_infinite}")
print(f"Rows with missing/invalid phenoage: {n_nan}")

# Filter to only valid, finite results for summary stats
df_valid = df[np.isfinite(df["phenoage"])].copy()
print(f"Valid rows remaining: {df_valid.shape}")

print(f"\nAverage age gap (biological - chronological): {df_valid['age_gap'].mean():.2f} years")
print(f"People aging FASTER than expected (positive gap): {(df_valid['age_gap'] > 0).sum()}")
print(f"People aging SLOWER than expected (negative gap): {(df_valid['age_gap'] < 0).sum()}")

# Save only the valid rows as the final clean output
df_valid.to_csv("phenoage_results.csv", index=False)
print("\nSaved cleaned results to phenoage_results.csv")
