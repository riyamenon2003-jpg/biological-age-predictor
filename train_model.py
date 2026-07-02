import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# Load the PhenoAge results (has our cleaned biomarkers + calculated PhenoAge)
df = pd.read_csv("phenoage_results.csv")

# Define the 9 biomarkers as our input features
features = [
    "albumin_gL", "creatinine_umolL", "glucose_mmolL", "crp",
    "lymphocyte_pct", "mcv", "rdw", "alk_phosphatase", "wbc"
]

X = df[features]
y = df["age"]  # we're predicting actual chronological age from biomarkers

# Split into training and testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train a Random Forest model
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Predict on the test set
y_pred = model.predict(X_test)

# Evaluate performance
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Absolute Error: {mae:.2f} years")
print(f"R² Score: {r2:.3f}")

# Which biomarkers mattered most?
importances = pd.Series(model.feature_importances_, index=features)
importances = importances.sort_values(ascending=False)

print("\nFeature importance (which biomarkers predict age best):")
print(importances)

# Save predictions alongside actual age for comparison
results = X_test.copy()
results["actual_age"] = y_test
results["predicted_age"] = y_pred
results["ml_age_gap"] = results["predicted_age"] - results["actual_age"]
results.to_csv("ml_predictions.csv", index=False)

print("\nSaved test set predictions to ml_predictions.csv")
