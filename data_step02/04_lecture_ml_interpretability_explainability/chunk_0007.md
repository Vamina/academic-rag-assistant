---
auteur du cours: Lina Faik
chunk_index: 7
document_dir: data_step01\04_lecture_ml_interpretability_explainability
page_end: 61
page_start: 55
source: data_step00/04_lecture_ml_interpretability_explainability.pdf
title: 04_lecture_ml_interpretability_explainability
---

## Activation Layer Visualization

Neural networks consist of layers, each of which performs certain operations on the input data. When data passes data through a neural network, the input undergoes transformations at each layer, and activations represent the output of these transformations.

Extracting activations can be useful for various purposes, including:

-Understanding feature importance

-Visualizing learned representations

-Identifying biases or artifacts

-Explaining predictions:

Shading/shadow detectors emerge in Sun-CNN: Test images and the corresponding activation maps of certain units in conv3 and conv4 layers of Sun-CNN. Despite being trained on image-level label (the relative sun position), our Sun-CNN automatically learns to fire on shadings (conv3) and shadows (conv4). Source

## Occlusion Sensitivity

Occlusion sensitivity involves systematically occluding or masking parts of the input data and observing the impact on the model's predictions.

By measuring how predictions change when certain input regions are obscured, occlusion sensitivity can reveal which parts of the input are crucial for the model's decision-making.

## Two benefits:

-Interpretation of model decisions: It helps localize the regions of the input data that the model relies on for making predictions, providing insights into where the model focuses its attention.

-Examination of robustness: It can also assess the robustness of the model by evaluating how predictions change in response to variations in input regions, highlighting areas where the model may be sensitive or insensitive to perturbations.

## Gradient-weighted Class Activation Mapping (GradCAM)

Technique for visualizing which parts of an input image contribute most to the prediction of a specific class by a convolutional neural network (CNN).

-It works by computing the gradients of the target class score with respect to the feature maps of the last convolutional layer of the CNN.

-It generates a heatmap that highlights the regions in the input image that are most relevant for the model's prediction of the target class.

GradCAM offers insights into where the model directs its attention within the input image, facilitating the interpretation and verification of model behavior.

(a)Label:Absent

Prediction:Absent

Likelihood:0.98 Grad-CAM

(b)Label:Present Prediction:PresentLikelihood:0.62

(c)Label:EquivocalPrediction:EquivocalLikelihood:0.87

(d)Label:Absent

(e)Label:Present

Prediction:Present

(f)Label:Equivocal

Likelihood:0.83

Likelihood:0.98

Prediction:Equivocal

Likelihood:0.68
