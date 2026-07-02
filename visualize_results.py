import pandas as pd
import matplotlib.pyplot as plt

# Load your PhenoAge results
df = pd.read_csv("phenoage_results.csv")

# Create a figure with two charts side by side
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Chart 1: Chronological age vs Biological age (scatter plot)
axes[0].scatter(df["age"], df["phenoage"], alpha=0.3, s=10, color="#4C72B0")
axes[0].plot([18, 85], [18, 85], color="red", linestyle="--", label="Perfect match line")
axes[0].set_xlabel("Chronological Age")
axes[0].set_ylabel("Biological Age (PhenoAge)")
axes[0].set_title("Chronological vs Biological Age")
axes[0].legend()

# Chart 2: Distribution of age gaps
axes[1].hist(df["age_gap"], bins=40, color="#55A868", edgecolor="white")
axes[1].axvline(0, color="red", linestyle="--", label="No gap")
axes[1].set_xlabel("Age Gap (Biological - Chronological)")
axes[1].set_ylabel("Number of People")
axes[1].set_title("Distribution of Biological Age Gap")
axes[1].legend()

plt.tight_layout()
plt.savefig("biological_age_chart.png", dpi=200)
print("Saved chart as biological_age_chart.png")

plt.show()