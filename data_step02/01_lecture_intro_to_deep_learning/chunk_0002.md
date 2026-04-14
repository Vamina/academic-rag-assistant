---
auteur du cours: Lina Faik
chunk_index: 2
document_dir: data_step01\01_lecture_intro_to_deep_learning
page_end: 35
page_start: 24
source: data_step00/01_lecture_intro_to_deep_learning.pdf
title: 01_lecture_intro_to_deep_learning
---

## Learning rate

With a very high learning rate, the loss might oscillate wildly across epochs, showing erratic behavior with large fluctuations.

A very low learning rate may result in slow convergence, where the loss decreases gradually across epochs.

An appropriately adjusted learning rate typically results in a smooth and steady decrease in loss across epochs, indicating effective convergence towards the optimal solution.

## Optimizers

Optimizers are used to update the parameters (weights and biases) of a neural network during training in order to minimize the loss function and improve the model's performance.

-Stochastic Gradient Descent (SGD)

-RMSProp (Root Mean Square Propagation)

-AdaGrad (Adaptive Gradient Algorithm)

-Adam (Adaptive Moment Estimation)

model = Sequential() model.add(Dense(32, input_dim= 364) model.add(Activation('tanh')) model.add(Dense(1)) model.add(Activate('softmax')) model.compile( loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'] )

## Regularization

Regularization techniques are methods used to prevent overfitting, a phenomenon where a model learns to memorize the training data excessively without generalizing well to unseen data.

Regularization techniques introduce constraints or penalties during the training process to encourage simpler models that generalize better.

## ✓ L2 Regularization (Ridge):

-It adds a penalty term to the loss function that is proportional to the square of the weights.

-It discourages large weights and thus helps in preventing overfitting by penalizing overly complex models.

## ✓ L1 Regularization (Lasso):

-It adds a penalty term to the loss function that is proportional to the absolute value of the weights.

-It encourages sparsity in the weight matrix, leading to some weights being exactly zero and thus feature selection.

## ✓ Elastic Net Regularization:

-It combines both L1 and L2 penalties in the loss function.

## ✓ Early Stopping:

-Training is stopped when the performance of the model on a validation set starts to degrade.

-It prevents the model from overfitting by halting the training process before it starts to memorize the noise in the training data.

## ✓ Dropout:

-Randomly selected neurons are ignored during training with a certain probability.

-It prevents co-adaptation of neurons and encourages the network to learn more robust features.

## ✓ Batch Normalization:

-It normalizes the activations of each layer to have zero mean and unit variance.

-It accelerates training and improves model stability by reducing internal covariate shift.

## Hands-On Session 1/2

## Deep Learning Architectures

CNNs for Images and RNNs for Sequences
