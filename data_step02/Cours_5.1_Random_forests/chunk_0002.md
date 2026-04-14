---
auteur du cours: Alexis Bogroff
chunk_index: 2
document_dir: data_step01\Cours_5.1_Random_forests
page_end: 12
page_start: 10
source: data_step00/Cours_5.1_Random_forests.pdf
title: Cours_5.1_Random_forests
---

## Random Forest and Dataset Size

## Best Suited for Small to Medium-Sized Datasets:

Scalability and Training Time: Handles moderately large datasets, but computational and memory demands increase significantly with size.

Interpretability: Ideal for smaller datasets where feature importance scores provide actionable insights.

Data Requirements: Performs well with limited data by combining weak signals into strong predictions, unlike deep learning which requires large datasets.

## Caution:

For very large datasets, consider alternatives like Gradient Boosted Trees (e.g., XGBoost, LightGBM) or Deep Learning .

## Why Businesses Rarely Use Random Forest in Production

## Challenges in Business Adoption:

Interpretability Requirements: Businesses prefer models like Logistic Regression that provide clear decision rules.

Computational Costs: Random Forest is slow for large datasets, making XGBoost or LightGBM better alternatives.

Deployment Complexity: Requires more memory and processing power compared to simpler models.

Regulatory Concerns: Industries like finance and healthcare need transparent models to comply with regulations.

Preference for Simplicity: Businesses often prioritize models that are easy to maintain and explain to stakeholders.

## Where Random Forest is Most Practical

## RF is commonly used in:

Exploratory Analysis: Identifying important features before using simpler models.

Research and Prototyping: Initial modeling before transitioning to more interpretable models for production.

Backend Systems: Fraud detection, risk assessment, and anomaly detection where explanations are less critical.

Takeaway: RF is powerful but often replaced by simpler or more efficient models in production settings.

## Comparison with Previous Classification Models

## Key Comparison:

| Aspect | Logistic Regression | KNN | Random Forest |
|----------------------|-----------------------|------------------|-------------------|
| Data Type | Num/Categ | Num/Categ | Num/Categ |
| Interpretability | High | Low | Medium |
| Overfitting Risk | Low if Regularized | Depends on K | Low |
| Computational Cost | Low | High (Inference) | Medium (Training) |
| Handles Missing Data | No | No | Yes |
| Non-Linearity | No | Yes | Yes |
| Large Datasets | Good | Bad | Average |
| Feature Importance | Yes | No | Yes |
