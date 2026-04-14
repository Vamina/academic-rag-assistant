---
auteur du cours: Alexis Bogroff
chunk_index: 2
document_dir: data_step01\Cours_5.2_Boosting
page_end: 19
page_start: 13
source: data_step00/Cours_5.2_Boosting.pdf
title: Cours_5.2_Boosting
---

## Weight Update Formula

Main Concept : AdaBoost updates sample weights using the rule:

w ( m ) i : Current weight of sample i

α m : Reliability of classifier h m ( x )

y i : True label of sample i ( ± 1)

h m ( x i ) : Prediction of classifier m

## Explanation

If sample correctly classified:

i.e. y i = h m ( x i )

thus y i h m ( x i ) = 1

thus e -α m will be smaller than 1, and even closer to 0 as α m is large.

wich implies that the previous weight w i will de reduced by the update.

If sample is misclassified ( y i = h m ( x i )), the weight will be increased by the update.

This forces the next model to focus on past errors .

## Effect of Quality (Informativeness) of Previous Model

## Main Concept

α m measures the quality of the previous model.

If the model was highly accurate (low error), then α m is large, and the weight update is significant.

If the model was close to random guessing (error ≈ 0 . 5), then α m ≈ 0, and weights remain almost unchanged.

This prevents giving too much importance to unreliable models.

If α m is large (previous model was good, i.e. informative):

For a correctly classified point, e -α m tends faster to 0.

For a misclassified point, e α m become large faster.

Extreme Example with α m = 5:

then e -5 ≈ 0 . 0067 (high weight reduction for a correct point).

then e 5 ≈ 148 (significant weight increase for a misclassified point).

## Number of Weak Models in AdaBoost

M is a hyperparameter in AdaBoost.

Too few models ( M is small) ⇒ Underfitting.

Too many models ( M is large) ⇒ Overfitting risk, longer training time.

Start with M = 50 or M = 100, and tune based on performance.

Use cross-validation to find the best number of weak learners.

## Introduction to Gradient Boosting

Boosting algorithm based on gradient descent.

Iterative improvement of a weak model.

Used in regression and classification.

## How GBM Works

## Main Steps:

Model initialization: F 0 ( x ) = arg min c ∑ n i =1 L ( y i , c )

Compute pseudo-residuals:

Fit a weak learner h m ( x ) to these residuals.

Optimize the step size:

Update the model:

## Difference Between GBM and AdaBoost

## AdaBoost:

Implicitly minimizes an exponential loss function.

Adjusts sample weights based on misclassification.

Primarily designed for classification, but regression variants (AdaBoost.R) exist.

## Gradient Boosting:

Minimizes any differentiable loss function (e.g., squared error, log-loss).

Uses a gradient descent approach to optimize the weak learners.

Works well for both regression and classification.

## Advantages of GBM over AdaBoost:

More flexible: Can handle different loss functions, making it natively suitable for both regression and classification.

More robust to noise and outliers compared to AdaBoost, which can be sensitive due to its (exponentially) reweighting mechanism.

Can regularize models effectively using techniques like shrinkage, subsampling (stochastic gradient boosting), and tree constraints.

Generally achieves higher predictive accuracy, especially for complex datasets. March 2, 2025

## Regularization in GBM vs AdaBoost
