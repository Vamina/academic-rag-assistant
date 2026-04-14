---
auteur du cours: Lina Faik
chunk_index: 3
document_dir: data_step01\04_lecture_ml_interpretability_explainability
page_end: 30
page_start: 22
source: data_step00/04_lecture_ml_interpretability_explainability.pdf
title: 04_lecture_ml_interpretability_explainability
---

## Model-Agnostic Techniques

-Techniques applicable to any machine learning model, regardless of its underlying architecture or complexity.

-They do not rely on knowledge of the internal workings of the model.

-Instead, they focus on understanding the model's behavior based solely on its input-output relationship.

Examples: LIME and SHAP (explained in the next slides).

## Surrogate models

Suppose you have a complex black-box model, with a complex black-box model, such as a deep neural network or gradient boosting machine, known for high predictive accuracy but lacking interpretability.

-Construct a surrogate model using simpler, interpretable techniques like decision trees, linear models, or rule-based models. Train the surrogate model using predictions from the complex black-box model as the target variable, leveraging the same input features.

-Analyze the internal workings of the surrogate model to understand the relationships between input features and predictions.

-Validate the surrogate model's performance by comparing its predictions to the original model's predictions on a separate validation dataset. Ensure that the surrogate model accurately captures the behavior of the original model.

## Feature importance methods

Techniques to assess the contribution or importance of input features in making predictions or classifications in machine learning models. These methods help identify which features have the most significant influence on the model's output.

-Permutation importance

-Mean decrease impurity

-Partial dependence plots (PDP)

-SHAP values (SHapley Additive exPlanations)

## Feature importance methods - Permutation importance

-It measures the decrease in a model's performance (e.g., accuracy, R-squared) when the values of a feature are randomly shuffled.

-By observing how shuffling the feature impacts model performance, permutation importance quantifies the feature's importance relative to others. Features with larger decreases in performance after permutation are considered more important.

-Model-agnostic techniques and thus can be applied to any fitted estimator. It can also be calculated multiple times with different permutations of the feature, further providing a measure of the variance in the estimated feature importances for the specific trained model.

## Feature importance methods - Mean decrease impurity (MDI)

-MDI is commonly used in tree-based ensemble models such as Random Forests and Gradient Boosting Machines.

-It measures the decrease in impurity (e.g., Gini impurity) in decision nodes when splitting on a particular feature.

-Features that lead to the largest decrease in impurity across all decision nodes are deemed more important.
