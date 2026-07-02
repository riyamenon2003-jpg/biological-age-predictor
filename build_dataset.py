import pandas as pd

# Load each file
demo = pd.read_sas("data/demographics.xpt", format="xport")
bio = pd.read_sas("data/biochemistry.xpt", format="xport")
cbc = pd.read_sas("data/cbc.xpt", format="xport")
crp = pd.read_sas("data/crp.xpt", format="xport")

# Keep only the columns we need from each file

# Demographics: participant ID + age
demo_small = demo[["SEQN", "RIDAGEYR"]]

# Biochemistry: albumin, creatinine, glucose, alkaline phosphatase
bio_small = bio[["SEQN", "LBXSAL", "LBXSCR", "LBXSGL", "LBXSAPSI"]]

# CBC: lymphocyte %, mean cell volume, red cell distribution width, white blood cell count
cbc_small = cbc[["SEQN", "LBXLYPCT", "LBXMCVSI", "LBXRDW", "LBXWBCSI"]]

# CRP: C-reactive protein
crp_small = crp[["SEQN", "LBXHSCRP"]]

# Merge everything together on SEQN (the participant ID)
merged = demo_small.merge(bio_small, on="SEQN", how="inner")
merged = merged.merge(cbc_small, on="SEQN", how="inner")
merged = merged.merge(crp_small, on="SEQN", how="inner")

print(f"Before dropping missing values: {merged.shape}")

# Drop anyone missing any of our key values
merged_clean = merged.dropna()

print(f"After dropping missing values: {merged_clean.shape}")

# Rename columns to be human-readable
merged_clean = merged_clean.rename(columns={
    "RIDAGEYR": "age",
    "LBXSAL": "albumin",
    "LBXSCR": "creatinine",
    "LBXSGL": "glucose",
    "LBXSAPSI": "alk_phosphatase",
    "LBXLYPCT": "lymphocyte_pct",
    "LBXMCVSI": "mcv",
    "LBXRDW": "rdw",
    "LBXWBCSI": "wbc",
    "LBXHSCRP": "crp"
})

# Save the cleaned dataset so we can use it later
merged_clean.to_csv("clean_dataset.csv", index=False)

print("\nSaved cleaned dataset to clean_dataset.csv")
print(merged_clean.head())
