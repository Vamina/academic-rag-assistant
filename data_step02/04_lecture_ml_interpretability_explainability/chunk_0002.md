---
auteur du cours: Lina Faik
chunk_index: 2
document_dir: data_step01\04_lecture_ml_interpretability_explainability
page_end: 22
page_start: 12
source: data_step00/04_lecture_ml_interpretability_explainability.pdf
title: 04_lecture_ml_interpretability_explainability
---

## What Are the Challenges?

-Complexity of Models

-Black-Box Nature

-Trade-off with Performance

-Context Dependence

-Dynamic Data and Models

## What Ethical Aspects and Pitfalls To Consider?

-Bias and Fairness

-Privacy Concerns

-Transparency and Accountability

-Misinterpretation and Misuse

-Regulatory Compliance

## Fundamental Techniques

## Model Interpretability

## Intrinsic analysis

Some model internal workings are easily understandable and interpretable by humans. These models are inherently transparent, making it straightforward to understand how they make predictions or classifications.

-Linear models

-Sparse models (Lasso / Ridge)

-Decision trees

## Intrinsic analysis - Linear models

-Linear regression (regression tasks) and logistic regression (classification tasks) models are inherently interpretable.

-They make predictions by computing a weighted sum of input features, where each feature's weight represents its contribution to the output.

-The coefficients in these models directly indicate the importance and direction of each feature's influence on the prediction.

## Intrinsic analysis - Sparse models (Lasso / Ridge)

-Sparse models encourage sparsity in the model's parameters, leading to a smaller subset of features that have non-zero weights.

-Techniques like L1 regularization (Lasso) or L2 regularization (Ridge) penalize the absolute value of the model's weights, promoting feature selection.

-They simplify interpretation by focusing on a subset of relevant features.

## Intrinsic analysis - Decision trees

-They recursively partition the feature space into binary decisions based on feature thresholds.

-Each node in the tree represents a decision based on a feature, and each branch corresponds to a possible outcome.

-The tree structure provides a clear and intuitive representation of the decision-making process.

-Decision tree ensembles, such as Random Forests and Gradient Boosted Trees, are also intrinsically interpretable models.

-While each individual decision tree in the ensemble is interpretable on its own, the ensemble combines multiple trees to form a stronger, more robust model.

-It retains interpretability by aggregating the predictions of individual trees and providing insights into the collective decision-making process.

## Model-Specific Techniques vs. Model-Agnostic Techniques

## Model-Specific Techniques

-Techniques are tailored to a particular type of machine learning model or architecture.

-They leverage knowledge of the internal workings and assumptions of the model to provide insights into its decision-making process.

Examples: Decision trees, linear models, rule-based models, etc.

## Model-Agnostic Techniques

-Techniques applicable to any machine learning model, regardless of its underlying architecture or complexity.

-They do not rely on knowledge of the internal workings of the model.

-Instead, they focus on understanding the model's behavior based solely on its input-output relationship.

Examples: LIME and SHAP (explained in the next slides).
