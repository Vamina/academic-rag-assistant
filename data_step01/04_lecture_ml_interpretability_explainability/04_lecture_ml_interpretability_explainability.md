<!-- source_pdf: data_step00/04_lecture_ml_interpretability_explainability.pdf -->

<!-- page: 1 -->


## ML Interpretability & Explainability

Machine Learning 2


<!-- page: 2 -->


## Table of contents

|   01 | Introduction           |   04 | Advanced Approaches   |
|------|------------------------|------|-----------------------|
|   02 | Fundamental Techniques |   05 | Hands-On Session 2/2  |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A    |


<!-- page: 3 -->


## Table of contents

|   01 | Introduction           |   04 | Advanced Approaches   |
|------|------------------------|------|-----------------------|
|   02 | Fundamental Techniques |   05 | Hands-On Session 2/2  |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A    |


<!-- page: 4 -->


01

## Introduction


<!-- page: 5 -->


## 01. Introduction

## What is Model Interpretability?

Let's say you have a machine learning model that predicts whether a loan application should be approved or rejected based on various factors such as income, and employment status, etc.

-How did the model use these factors to make its predictions ?

-For example, does the model prioritize credit score over income when making decisions?

-What is the significance of each factor in the decision-making process?

-For instance, does a higher income always lead to a higher likelihood of loan approval?


<!-- page: 6 -->


01. Introduction

## What is Model Interpretability?

Model interpretability refers to the degree to which a human can understand and explain the predictions made by a machine learning model, as well as the factors that influenced those predictions.

It involves understanding the inner workings of the model:

-the relationships between input features and output predictions

-the significance of individual features, and

-the overall decision-making process.


<!-- page: 7 -->


## 01. Introduction

## What is Model Explainability?

A loan applicant receives a rejection from the loan approval model and wants to understand why their application was denied.

-Model explainability techniques can provide a personalized explanation by highlighting specific factors in the applicant's profile.

-For instance, the explanation could point out that while the applicant has a decent income, their credit score is below the threshold set.

-Beyond just explaining the decision, model explainability offers actionable insights for applicants to improve their chances of approval.


<!-- page: 8 -->


## 01. Introduction

## What is Model Explainability?

Model explainability is the process of providing understandable explanations or justifications for the predictions made by a machine learning model.

It focuses on explaining why a particular prediction was made, typically in a human-understandable format, such as natural language or visual representations.

Model explainability helps users, stakeholders, or end-users understand the rationale behind the model's predictions, which can be crucial for building trust, debugging, or improving its performance.


<!-- page: 9 -->


## 01. Introduction

## Why Are the Interpretability and Explicability of Models Essential?

-Trust and Accountability

-Bias Detection and Mitigation

-Accountability and Fairness

-Compliance and Regulation

-Insight Generation

Examples of polemics: ProPublica's COMPAS Scandal, Automated Mortgage Approval Scandal, Facebook's News Feed Algorithm, Automated Hiring Systems, etc.


<!-- page: 10 -->


## 01. Introduction

## Where Are Model Interpretability and Explainability Crucial?

Healthcare

Diagnostic Systems

Drug Discovery

Risk Assessment

Fraud Detection

Self-Driving Cars

Robotics

Sales Forecasting

Chatbots and Virtual Assistants

Finance

Autonomous Systems

Customer Service and Personalization


<!-- page: 11 -->


## 01. Introduction

## What Are the Challenges?

-Complexity of Models

-Black-Box Nature

-Trade-off with Performance

-Context Dependence

-Dynamic Data and Models


<!-- page: 12 -->


## 01. Introduction

## What Ethical Aspects and Pitfalls To Consider?

-Bias and Fairness

-Privacy Concerns

-Transparency and Accountability

-Misinterpretation and Misuse

-Regulatory Compliance


<!-- page: 13 -->


## Table of contents

|   01 | Introduction           |   04 | Advanced Approaches   |
|------|------------------------|------|-----------------------|
|   02 | Fundamental Techniques |   05 | Hands-On Session 2/2  |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A    |


<!-- page: 14 -->


02

## Fundamental Techniques


<!-- page: 15 -->


## 02. Fundamental Techniques

## Model Interpretability

## Intrinsic analysis

Some model  internal workings are easily understandable and interpretable by humans. These models are inherently transparent, making it straightforward to understand how they make predictions or classifications.

-Linear models

-Sparse models (Lasso / Ridge)

-Decision trees


<!-- page: 16 -->


## 02. Fundamental Techniques

## Model Interpretability

## Intrinsic analysis - Linear models

-Linear regression (regression tasks)  and logistic regression (classification tasks) models are inherently interpretable.

-They make predictions by computing a weighted sum of input features, where each feature's weight represents its contribution to the output.

-The coefficients in these models directly indicate the importance and direction of each feature's influence on the prediction.


<!-- page: 17 -->


## 02. Fundamental Techniques

## Model Interpretability

## Intrinsic analysis - Sparse models (Lasso / Ridge)

-Sparse models encourage sparsity in the model's parameters, leading to a smaller subset of features that have non-zero weights.

-Techniques like L1 regularization (Lasso) or L2 regularization (Ridge)  penalize the absolute value of the model's weights, promoting feature selection.

-They simplify interpretation by focusing on a subset of relevant features.


<!-- page: 18 -->


## 02. Fundamental Techniques

## Model Interpretability

## Intrinsic analysis - Decision trees

-They recursively partition the feature space into binary decisions based on feature thresholds.

-Each node in the tree represents a decision based on a feature, and each branch corresponds to a possible outcome.

-The tree structure provides a clear and intuitive representation of the decision-making process.


<!-- page: 19 -->


## 02. Fundamental Techniques

## Model Interpretability

## Intrinsic analysis - Decision trees

-Decision tree ensembles, such as Random Forests and Gradient Boosted Trees, are also intrinsically interpretable models.

-While each individual decision tree in the ensemble is interpretable on its own, the ensemble combines multiple trees to form a stronger, more robust model.

-It retains interpretability by aggregating the predictions of individual trees and providing insights into the collective decision-making process.


<!-- page: 20 -->


## 02. Fundamental Techniques

## Model Interpretability


<!-- page: 21 -->


## 02. Fundamental Techniques

## Model Interpretability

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


<!-- page: 22 -->


## 02. Fundamental Techniques

## Model Interpretability

## Surrogate models

Suppose you have a complex black-box model,  with a complex black-box model, such as a deep neural network or gradient boosting machine, known for high predictive accuracy but lacking interpretability.


<!-- page: 23 -->


## 02. Fundamental Techniques

## Model Interpretability

## Surrogate models

-Construct a surrogate model using simpler, interpretable techniques like decision trees, linear models, or rule-based models. Train the surrogate model using predictions from the complex black-box model as the target variable, leveraging the same input features.

-Analyze the internal workings of the surrogate model to understand the relationships between input features and predictions.

-Validate the surrogate model's performance by comparing its predictions to the original model's predictions on a separate validation dataset. Ensure that the surrogate model accurately captures the behavior of the original model.


<!-- page: 24 -->


## 02. Fundamental Techniques

## Model Interpretability

## Feature importance methods

Techniques to assess the contribution or importance of input features in making predictions or classifications in machine learning models. These methods help identify which features have the most significant influence on the model's output.

-Permutation importance

-Mean decrease impurity

-Partial dependence plots (PDP)

-SHAP values (SHapley Additive exPlanations)


<!-- page: 25 -->


## 02. Fundamental Techniques

## Model Interpretability

## Feature importance methods - Permutation importance

-It measures the decrease in a model's performance (e.g., accuracy, R-squared) when the values of a feature are randomly shuffled.

-By observing how shuffling the feature impacts model performance, permutation importance quantifies the feature's importance relative to others. Features with larger decreases in performance after permutation are considered more important.

-Model-agnostic techniques and thus can be applied to any fitted estimator. It can also be calculated multiple times with different permutations of the feature, further providing a measure of the variance in the estimated feature importances for the specific trained model.


<!-- page: 26 -->


## 02. Fundamental Techniques

## Model Interpretability


<!-- page: 27 -->


## 02. Fundamental Techniques

## Model Interpretability


<!-- page: 28 -->


## 02. Fundamental Techniques

## Model Interpretability


<!-- page: 29 -->


## 02. Fundamental Techniques

## Model Interpretability

## Feature importance methods - Mean decrease impurity (MDI)

-MDI is commonly used in tree-based ensemble models such as Random Forests and Gradient Boosting Machines.

-It measures the decrease in impurity (e.g., Gini impurity) in decision nodes when splitting on a particular feature.

-Features that lead to the largest decrease in impurity across all decision nodes are deemed more important.


<!-- page: 30 -->


## 02. Fundamental Techniques

## Model Interpretability

## Feature importance methods - Partial dependence plots (PDP)

-PDP illustrate the relationship between a feature and the predicted outcome while holding other features constant. They show the average effect of varying a single feature across its entire range on the model's predictions.

-Agnostic method that provides insights into how changes in a specific feature influence the model's predictions, allowing for interpretation of the model's behavior.

-PDPs are commonly visualized as line plots or heatmaps, where the x-axis represents the range of values for the feature of interest, and the y-axis represents the predicted outcome.


<!-- page: 31 -->


## 02. Fundamental Techniques

## Model Interpretability


<!-- page: 32 -->


## 02. Fundamental Techniques

## Model Interpretability

## Feature importance methods - SHAP Values

-Introduced by Lloyd Shapley in 1953 as a solution concept in cooperative game theory. They aim to fairly distribute the surplus generated by cooperation among players in a coalition.

-Shapley values quantify the marginal contribution of each player to the total surplus generated by a coalition. They measure how much each player adds to the overall cooperation when joining different subsets of players.

-They consider all possible permutations of players forming coalitions and calculate the average marginal contribution of each player across these permutations. This ensures fairness by accounting for every player's contribution in different cooperative scenarios.


<!-- page: 33 -->


## 02. Fundamental Techniques

## Model Interpretability

## Feature importance methods - SHAP Values

-In ML, Shapley values are adapted to measure the contribution of each feature to a model's prediction. They allocate credit to each feature based on its marginal impact on the prediction when considering all possible subsets of features.

-It's a model agnostic technique that can be applied for:

-Model interpretability

-Local explanations

-SHAP values can be visualized in various ways, such as summary plots, force plots, and dependence plots.


<!-- page: 34 -->


## 02. Fundamental Techniques

## Model Interpretability

## Feature importance plots


<!-- page: 35 -->


## 02. Fundamental Techniques

## Model Interpretability

## Partial Dependence Plot


<!-- page: 36 -->


## 02. Fundamental Techniques

## Model Interpretability

## Advantages

-Model-agnostic, meaning it can be applied to any ML model.

-It offers interpretable explanations not only for individual predictions but also for the overall behavior of the model.

-Visualizations of SHAP values, such as summary plots, force plots, and dependence plots, provide intuitive insights into how individual features influence model predictions.

## ❌ Limitations:

-Can be computationally expensive to compute, especially for large datasets and complex models.

-Like any interpretation technique, the effectiveness of SHAP values depends on the quality and representativeness of the data and the model's performance.


<!-- page: 37 -->


## 02. Fundamental Techniques

## Model Explainability

## Common model explainability techniques:

-Sensitivity Analysis:

-Counterfactual Explanations

-LIME (Local Interpretable Model-agnostic Explanations)

-SHAP (SHapley Additive exPlanations)


<!-- page: 38 -->


## 02. Fundamental Techniques

## Model Explainability

## SHAP (SHapley Additive exPlanations)

-Provides local explanations by quantifying the contribution of each feature to a prediction using Shapley values, offering insights into how each feature influences the prediction for a specific instance.


<!-- page: 39 -->


## 02. Fundamental Techniques

## Model Explainability

## LIME (Local Interpretable Model-agnostic Explanations):

-Model-agnostic explanation technique designed to provide local, interpretable explanations for individual predictions of machine learning models, particularly complex, black-box models.

-It works by approximating the complex model's behavior with a simpler, interpretable model around the instance of interest.


<!-- page: 40 -->


## 02. Fundamental Techniques

## Model Explainability

-Local explanations: It  focuses on generating local explanations for individual predictions rather than explaining the entire model's behavior.

-Perturbation and sampling: it perturbs the input data around the instance of interest by creating slightly modified versions of the instance. It then samples from this perturbed dataset to generate a subset of instances.

-Model fitting: For each sampled instance, LIME observes how the model's predictions change compared to the original prediction. It fits a simpler, interpretable model to these perturbed instances, weighting them based on their similarity to the instance of interest.

-Local Interpretation: The fitted interpretable model serves as a local approximation of the complex model's behavior around the instance of interest. It provides insights into which features are most influential and how changes in these features affect the prediction.


<!-- page: 41 -->


## 02. Fundamental Techniques

## Model Explainability

Intercept0.3625304713701771 Prediction_1ocal [0.38617485] Right: 0.41

## Prediction probabilities

died

| gender   |   1.00 |
|----------|--------|
| class    |      0 |
| embarked |      1 |
| fare     |     25 |
| sibsp    |      0 |
| age      |     47 |
| parch    |      0 |


<!-- page: 42 -->


## 02. Fundamental Techniques

## Model Explainability

## Advantages

-Model-agnostic, meaning it can be applied to any ML model.

-It provides local, interpretable explanations that help users understand why a particular prediction was made.

-Simple and transparent.

## ❌ Limitations:

-Its explanations may vary depending on the choice of sampling and perturbation techniques, potentially leading to inconsistent results.

-It relies on the assumption that the local behavior of the complex model can be accurately captured by a simpler, interpretable model.

-Its explanations may not fully capture the nuances of the complex model, especially in cases where interactions between features are essential.

-


<!-- page: 43 -->


Break


<!-- page: 44 -->


## Table of contents

|   01 | Introduction           |   04 | Advanced Approaches   |
|------|------------------------|------|-----------------------|
|   02 | Fundamental Techniques |   05 | Hands-On Session 2/2  |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A    |


<!-- page: 45 -->


03

## Hands-On Session 1/2


<!-- page: 46 -->


## 03. Hands-On Session 1/2

Link to the notebook


<!-- page: 47 -->


## Table of contents

|   01 | Introduction           |   04 | Advanced Approaches   |
|------|------------------------|------|-----------------------|
|   02 | Fundamental Techniques |   05 | Hands-On Session 2/2  |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A    |


<!-- page: 48 -->


04

Advanced Approaches


<!-- page: 49 -->


## 04. Advanced Approaches

## DeepLift

Method for understanding the contribution of each feature to the output of a deep learning model. It aims to identify which features are most responsible for a particular prediction.

-DeepLIFT works by computing the difference between the activation of each neuron and its reference activation value (typically the average activation of the neuron across a dataset). This difference, known as the "contribution score," quantifies the impact of each feature on the neuron's activation.

-It uses a layer-wise propagation scheme to distribute the contribution scores backward through the network from the output layer to the input layer. This allows to attribute the model's predictions to specific input features.

-It  handles non-linearities in the network by distributing the contribution scores proportionally based on the gradients of the activation function.


<!-- page: 50 -->


## 04. Advanced Approaches

## DeepLift


<!-- page: 51 -->


## 04. Advanced Approaches

## DeepExplainer

Model-agnostic method for explaining the predictions of deep learning models. It extends the SHAP framework to deep neural networks, allowing users to gain insights into the contribution of each feature to the model's predictions. It's an enhanced version of the DeepLIFT algorithm.

-DeepExplainer computes SHAP values for each feature (e.g., pixel in an image) or neuron in the network by perturbing the input instance and observing how the model's predictions change.

-By comparing the model's predictions for the original instance and the perturbed instances, DeepExplainer quantifies the contribution of each feature or neuron to the prediction.


<!-- page: 52 -->


## 04. Advanced Approaches

## DeepExplainer

Model-agnostic method for explaining the predictions of deep learning models. It extends the SHAP framework to deep neural networks, allowing users to gain insights into the contribution of each feature to the model's predictions. It's an enhanced version of the DeepLIFT algorithm.

-It takes as inputs  a  model and a set of background datasets. The background image provides a baseline or reference point against which the model's predictions are compared.

-It computes SHAP values by perturbing the input data around the background image. By comparing the predictions for the perturbed instances to the predictions for the background image, it quantifies the contribution of each feature to the model's output.

-SHAP values allow users to interpret the model's predictions by attributing them to specific features. Positive SHAP values indicate features that contribute positively to the prediction, while negative values indicate features that contribute negatively.


<!-- page: 53 -->


## 04. Advanced Approaches


<!-- page: 54 -->


## 04. Advanced Approaches

## Activation Layer Visualization

Neural networks consist of layers, each of which performs certain operations on the input data. When data passes data through a neural network, the input undergoes transformations at each layer, and activations represent the output of these transformations.

Extracting activations can be useful for various purposes, including:

-Understanding feature importance

-Visualizing learned representations

-Identifying biases or artifacts

-Extracting activations can be useful for various purposes, including:

-Explaining predictions:


<!-- page: 55 -->


## 04. Advanced Approaches

## Activation Layer Visualization


<!-- page: 56 -->


## 04. Advanced Approaches

## Activation Layer Visualization

Shading/shadow detectors emerge in Sun-CNN: Test images and the corresponding activation maps of certain units in conv3 and conv4 layers of Sun-CNN. Despite being trained on image-level label (the relative sun position), our Sun-CNN automatically learns to fire on shadings (conv3) and shadows (conv4). Source


<!-- page: 57 -->


## 04. Advanced Approaches

## Occlusion Sensitivity

Occlusion sensitivity involves systematically occluding or masking parts of the input data and observing the impact on the model's predictions.

By measuring how predictions change when certain input regions are obscured, occlusion sensitivity can reveal which parts of the input are crucial for the model's decision-making.

## Two benefits:

-Interpretation of model decisions: It helps localize the regions of the input data that the model relies on for making predictions, providing insights into where the model focuses its attention.

-Examination of robustness: It can also assess the robustness of the model by evaluating how predictions change in response to variations in input regions, highlighting areas where the model may be sensitive or insensitive to perturbations.


<!-- page: 58 -->


## 04. Advanced Approaches

## Occlusion Sensitivity

Occlusion Sensitivity

Occlusion Sensitivity (High Resolution)


<!-- page: 59 -->


## 04. Advanced Approaches

## Gradient-weighted Class Activation Mapping (GradCAM)

Technique for visualizing which parts of an input image contribute most to the prediction of a specific class by a convolutional neural network (CNN).

-It works by computing the gradients of the target class score with respect to the feature maps of the last convolutional layer of the CNN.

-It generates a heatmap that highlights the regions in the input image that are most relevant for the model's prediction of the target class.

GradCAM offers insights into where the model directs its attention within the input image, facilitating the interpretation and verification of model behavior.


<!-- page: 60 -->


(a)Label:Absent

Image Input

ImageInput

OcclusionSensitivityMap

Prediction:Absent

Occlusion Sensitivity Map

Grad-CAM

Likelihood:0.98 Grad-CAM

(b)Label:Present Prediction:PresentLikelihood:0.62

Image input

Occlusion Sensitivity Map

Grad-CAM

(c)Label:EquivocalPrediction:EquivocalLikelihood:0.87

Image Input

(d)Label:Absent

Prediction:Absent

ImageInput

(e)Label:Present

Occlusion Sensitivity Map

Prediction:Present

Image Input

Occlusion SensitivityMap

(f)Label:Equivocal

Likelihood:0.83

Grad-CAM

Likelihood:0.98

Grad-CAM

Prediction:Equivocal

Likelihood:0.68


<!-- page: 61 -->


## 04. Advanced Approaches

## SmoothGrad

SmoothGrad is an enhanced version of the GradCAM technique, designed to mitigate noise in the resultant heatmaps and offer more dependable interpretations of model predictions.

-It generates multiple perturbed versions of the input image by adding random noise or perturbations.

-For each perturbed image, it computes the gradient-weighted class activation map (similar to GradCAM).

-The resulting activation maps from all perturbed images are averaged to produce a smooth and stable visualization of the important regions in the input image.

This approach stabilizes the heatmaps, yielding smoother and more reliable visualizations of critical image regions, thus facilitating a clearer understanding of the input features influencing the model's predictions.


<!-- page: 62 -->



<!-- page: 63 -->


Break


<!-- page: 64 -->


## Table of contents

|   01 | Introduction           |   04 | Advanced Approaches   |
|------|------------------------|------|-----------------------|
|   02 | Fundamental Techniques |   05 | Hands-On Session 2/2  |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A    |


<!-- page: 65 -->


05

## Hands-On Session 2/2


<!-- page: 66 -->


## 05. Hands-On Session 2/2

Link to the notebook


<!-- page: 67 -->


## Table of contents

|   01 | Introduction           |   04 | Advanced Approaches   |
|------|------------------------|------|-----------------------|
|   02 | Fundamental Techniques |   05 | Hands-On Session 2/2  |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A    |


<!-- page: 68 -->



<!-- page: 69 -->


05

Conclusion


<!-- page: 70 -->


Appendix


<!-- page: 71 -->


## Appendix

## Recommended reading

Interpretable Machine Learning: A Guide for Making Black Box Models Explainable, Christoph Molnar (2019)

Explainable AI: Interpreting, Explaining and Visualizing Deep Learning, Sergul Aydore and Adam Kosiorek (2020)

Interpretable Models in NLP, Yoav Goldberg and Omer Levy  (2019)

The Ethical Algorithm: The Science of Socially Aware Algorithm Design, Michael Kearns and Aaron Roth  (2019)

Building Machine Learning Powered Applications: Going from Idea to Product, Emmanuel Ameisen (2018)


<!-- page: 72 -->


Thank you!
