---
auteur du cours: Lina Faik
chunk_index: 8
document_dir: data_step01\04_lecture_ml_interpretability_explainability
page_end: 72
page_start: 62
source: data_step00/04_lecture_ml_interpretability_explainability.pdf
title: 04_lecture_ml_interpretability_explainability
---

## SmoothGrad

SmoothGrad is an enhanced version of the GradCAM technique, designed to mitigate noise in the resultant heatmaps and offer more dependable interpretations of model predictions.

-It generates multiple perturbed versions of the input image by adding random noise or perturbations.

-For each perturbed image, it computes the gradient-weighted class activation map (similar to GradCAM).

-The resulting activation maps from all perturbed images are averaged to produce a smooth and stable visualization of the important regions in the input image.

This approach stabilizes the heatmaps, yielding smoother and more reliable visualizations of critical image regions, thus facilitating a clearer understanding of the input features influencing the model's predictions.

## Appendix

## Recommended reading

Interpretable Machine Learning: A Guide for Making Black Box Models Explainable, Christoph Molnar (2019)

Explainable AI: Interpreting, Explaining and Visualizing Deep Learning, Sergul Aydore and Adam Kosiorek (2020)

Interpretable Models in NLP, Yoav Goldberg and Omer Levy (2019)

The Ethical Algorithm: The Science of Socially Aware Algorithm Design, Michael Kearns and Aaron Roth (2019)

Building Machine Learning Powered Applications: Going from Idea to Product, Emmanuel Ameisen (2018)
