# CRISPR-Cas9 Off-Target Activity Modeling Using ML

Computational biology and machine learning project exploring how CRISPR-Cas9 guide RNA mismatches influence off-target DNA cleavage activity.

This project uses the CIRCLE-seq dataset to engineer sequence-based features, analyze mismatch behavior, and build predictive ML models for off-target editing activity.

Note: other dataset for future discovery are attached

---

## Features

- Hamming distance feature engineering
- Positional mismatch analysis
- Seed-region mismatch quantification
- Logistic Regression baseline classifier
- Correlation and cleavage-strength visualization
- Interactive Streamlit dashboard for sequence exploration

---

## Tech Stack

- Python
- Pandas / NumPy
- Scikit-learn
- Streamlit
- Plotly
- Matplotlib / Seaborn

---

## Dataset

CIRCLE-seq off-target cleavage dataset  
~585,000 sgRNA/off-target sequence observations

---

## Key Feature

### Hamming Distance

Measures total nucleotide mismatches between sgRNA and off-target DNA sequences.

:contentReference[oaicite:0]{index=0}

---

## Dashboard Capabilities

Interactive filtering by:
- sgRNA sequence
- mismatch count
- seed-region mismatches

Visualizations include:
- mismatch count vs cleavage strength
- seed-region sensitivity analysis
- cleavage activity distributions

---

## Run Locally

```bash
pip install -r requirements.txt
streamlit run dashboard.py
```

---

## Future Improvements

- XGBoost and deep learning sequence models
- SHAP feature interpretability
- Transformer-based genomic embeddings
- CRISPR off-target risk scoring

---

## Focus Areas

- Computational Biology
- Machine Learning
- Biomedical AI
- Genomic Data Analysis
