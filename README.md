# Biological Age Prediction from Blood Biomarkers

A project exploring the gap between chronological age and biological age using real-world health data from the CDC's NHANES survey. Implements the published PhenoAge algorithm and compares it against a custom machine learning model trained on the same biomarkers.

## Overview

Chronological age (how many years you've been alive) and biological age (how "worn" your body actually is, based on measurable health markers) are not the same thing. This project uses 9 routine blood biomarkers to estimate biological age two different ways, then compares the results.

## Data Source

- **NHANES 2017-2018** (National Health and Nutrition Examination Survey), a nationally representative health survey run by the CDC/NCHS
- Public, de-identified data covering demographics, blood biochemistry, complete blood count, and inflammation markers
- Final analytic sample: 5,115 adults (18+) with complete data across all 9 biomarkers

## Methods

### 1. PhenoAge Algorithm

Implemented the Levine PhenoAge formula (Liu et al., 2018, corrected 2019), a validated clinical algorithm that estimates biological age from:

- Albumin
- Creatinine
- Glucose
- C-reactive protein (CRP)
- Lymphocyte percentage
- Mean cell volume (MCV)
- Red cell distribution width (RDW)
- Alkaline phosphatase
- White blood cell count

PhenoAge estimates the age at which an average person would carry the same mortality risk implied by a given biomarker profile, rather than predicting someone's literal age.

### 2. Machine Learning Model

Trained a Random Forest regressor on the same 9 biomarkers to directly predict chronological age, as a data-driven point of comparison to the fixed clinical formula.

- 80/20 train-test split
- Evaluated with Mean Absolute Error (MAE) and R²
- Feature importance extracted to identify which biomarkers were most predictive

## Results

| Metric | Value |
|---|---|
| Average PhenoAge gap (biological − chronological) | +3.02 years |
| People aging faster than expected | 3,092 |
| People aging slower than expected | 2,023 |
| ML model Mean Absolute Error | 12.48 years |
| ML model R² | 0.336 |

**Top predictors of age (ML feature importance):** glucose, mean cell volume (MCV), and creatinine ranked highest, differing somewhat from the fixed weighting used in the PhenoAge formula (which leans heavily on RDW).

## Key Takeaway

The two approaches answer different questions. PhenoAge estimates health-risk-adjusted age using a validated clinical formula, while the ML model attempts to directly predict actual age from biomarkers alone, with no built-in assumptions. The divergence between the two highlights the difference between a mortality-risk-calibrated clinical score and a raw statistical estimate, and reinforces that biomarkers alone only partially explain age.

## Tools Used

Python, pandas, NumPy, scikit-learn, NHANES public data files

## Limitations

- Single NHANES cycle (2017-2018); results may vary across cycles or populations
- PhenoAge was designed and validated for mortality risk stratification, not literal age prediction
- ML model uses default hyperparameters and has not been extensively tuned
- This project is for educational and portfolio purposes only and is not a medical or diagnostic tool

## References

Liu Z, Kuo PL, Horvath S, Crimmins E, Ferrucci L, Levine M. A new aging measure captures morbidity and mortality risk across diverse subpopulations from NHANES IV: A cohort study. *PLOS Medicine*. 2018 (corrected 2019).
