I recently built a project exploring the gap between chronological age and biological age using real health data, and wanted to share what I learned.

Using CDC NHANES data (a nationally representative U.S. health survey), I:

→ Implemented PhenoAge, a published clinical algorithm that estimates biological age from 9 blood biomarkers (albumin, creatinine, glucose, CRP, and more)
→ Built a Random Forest model from scratch to predict chronological age directly from the same biomarkers, as a data-driven comparison
→ Analyzed results across 5,000+ adults

A few findings that stood out:

On average, people in this dataset had a biological age about 3 years higher than their actual age, meaning many people's blood biomarkers reflect more health risk than their birthday would suggest.

My ML model and the clinical formula didn't agree on what mattered most. PhenoAge leans heavily on red cell distribution width, while my model found glucose and cell volume more predictive of age. That divergence says a lot about the difference between a mortality-risk-calibrated clinical score and a raw statistical model.

This was a great exercise in bridging genomics/biomarker science with practical data science, and a reminder that "biological age" is more of a lens than a single fixed number.

Built in Python using pandas, scikit-learn, and public NHANES data.

#Biotechnology #Genomics #Longevity #DataScience #Python #MachineLearning
