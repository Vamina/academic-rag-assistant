---
auteur du cours: Lina Faik
chunk_index: 5
document_dir: data_step01\04_lecture_ml_interpretability_explainability
page_end: 49
page_start: 38
source: data_step00/04_lecture_ml_interpretability_explainability.pdf
title: 04_lecture_ml_interpretability_explainability
---

## Model Explainability

## Common model explainability techniques:

-Sensitivity Analysis:

-Counterfactual Explanations

-LIME (Local Interpretable Model-agnostic Explanations)

-SHAP (SHapley Additive exPlanations)

## SHAP (SHapley Additive exPlanations)

-Provides local explanations by quantifying the contribution of each feature to a prediction using Shapley values, offering insights into how each feature influences the prediction for a specific instance.

## LIME (Local Interpretable Model-agnostic Explanations):

-Model-agnostic explanation technique designed to provide local, interpretable explanations for individual predictions of machine learning models, particularly complex, black-box models.

-It works by approximating the complex model's behavior with a simpler, interpretable model around the instance of interest.

-Local explanations: It focuses on generating local explanations for individual predictions rather than explaining the entire model's behavior.

-Perturbation and sampling: it perturbs the input data around the instance of interest by creating slightly modified versions of the instance. It then samples from this perturbed dataset to generate a subset of instances.

-Model fitting: For each sampled instance, LIME observes how the model's predictions change compared to the original prediction. It fits a simpler, interpretable model to these perturbed instances, weighting them based on their similarity to the instance of interest.

-Local Interpretation: The fitted interpretable model serves as a local approximation of the complex model's behavior around the instance of interest. It provides insights into which features are most influential and how changes in these features affect the prediction.

Intercept0.3625304713701771 Prediction_1ocal [0.38617485] Right: 0.41

## Prediction probabilities

died

| gender | 1.00 |
|----------|--------|
| class | 0 |
| embarked | 1 |
| fare | 25 |
| sibsp | 0 |
| age | 47 |
| parch | 0 |

-It provides local, interpretable explanations that help users understand why a particular prediction was made.

-Simple and transparent.

-Its explanations may vary depending on the choice of sampling and perturbation techniques, potentially leading to inconsistent results.

-It relies on the assumption that the local behavior of the complex model can be accurately captured by a simpler, interpretable model.

-Its explanations may not fully capture the nuances of the complex model, especially in cases where interactions between features are essential.

## Hands-On Session 1/2

Advanced Approaches
