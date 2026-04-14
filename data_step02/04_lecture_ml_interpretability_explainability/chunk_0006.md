---
auteur du cours: Lina Faik
chunk_index: 6
document_dir: data_step01\04_lecture_ml_interpretability_explainability
page_end: 54
page_start: 46
source: data_step00/04_lecture_ml_interpretability_explainability.pdf
title: 04_lecture_ml_interpretability_explainability
---

## 03. Hands-On Session 1/2

## 04. Advanced Approaches

## DeepLift

Method for understanding the contribution of each feature to the output of a deep learning model. It aims to identify which features are most responsible for a particular prediction.

-DeepLIFT works by computing the difference between the activation of each neuron and its reference activation value (typically the average activation of the neuron across a dataset). This difference, known as the "contribution score," quantifies the impact of each feature on the neuron's activation.

-It uses a layer-wise propagation scheme to distribute the contribution scores backward through the network from the output layer to the input layer. This allows to attribute the model's predictions to specific input features.

-It handles non-linearities in the network by distributing the contribution scores proportionally based on the gradients of the activation function.

## DeepExplainer

Model-agnostic method for explaining the predictions of deep learning models. It extends the SHAP framework to deep neural networks, allowing users to gain insights into the contribution of each feature to the model's predictions. It's an enhanced version of the DeepLIFT algorithm.

-DeepExplainer computes SHAP values for each feature (e.g., pixel in an image) or neuron in the network by perturbing the input instance and observing how the model's predictions change.

-By comparing the model's predictions for the original instance and the perturbed instances, DeepExplainer quantifies the contribution of each feature or neuron to the prediction.

Model-agnostic method for explaining the predictions of deep learning models. It extends the SHAP framework to deep neural networks, allowing users to gain insights into the contribution of each feature to the model's predictions. It's an enhanced version of the DeepLIFT algorithm.

-It takes as inputs a model and a set of background datasets. The background image provides a baseline or reference point against which the model's predictions are compared.

-It computes SHAP values by perturbing the input data around the background image. By comparing the predictions for the perturbed instances to the predictions for the background image, it quantifies the contribution of each feature to the model's output.

-SHAP values allow users to interpret the model's predictions by attributing them to specific features. Positive SHAP values indicate features that contribute positively to the prediction, while negative values indicate features that contribute negatively.
