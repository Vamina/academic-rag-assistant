<!-- source_pdf: data_step00/Cours_5.2_Boosting.pdf -->

<!-- page: 1 -->


## Lecture 7: Boosting Methods

## Alexis BOGROFF Course on Supervised Learning Problems @Albert School March 2, 2025


<!-- page: 2 -->


## Roadmap

Adaboost

Gradient Boosting (GBM)

Extreme Gradient Boosting (XGBoost)


<!-- page: 3 -->


## Roadmap

Adaboost

Gradient Boosting (GBM)

Extreme Gradient Boosting (XGBoost)


<!-- page: 4 -->


## What is Boosting?

Boosting is an ensemble learning technique that combines multiple weak learners to create a strong classifier.

Weak learners are often shallow decision trees (stumps).

Models are trained sequentially, with each model correcting the errors of its predecessor.

Reduces bias and variance, improving model performance.


<!-- page: 5 -->


## Boosting Framework

Given training data:

Boosting constructs an additive model:

where:

h m ( x ): Weak learners (e.g., decision trees)

α m : Model weights

M : Number of learners

Each learner corrects the mistakes of the previous one.


<!-- page: 6 -->


## AdaBoost (Adaptive Boosting)

## Key Steps:

Initialize weights: w (1) i = 1 n for all samples.

Train a weak learner h m ( x ).

Compute weighted error:

glyph[negationslash]

Compute weight of weak learner:

Update sample weights:

Final classifier:


<!-- page: 7 -->


## Training the Second Weak Model in AdaBoost

## Key Steps:

Train the second weak model h 2 ( x ) using the reweighted dataset. This decision stump selects the best split based on weighted Gini impurity .

Compute weighted error:

glyph[negationslash]

Compute weight of the second weak model:

Update sample weights:

Repeat the process by adjusting weights and training additional weak learners.


<!-- page: 8 -->


## Standard vs. Weighted Dataset in Decision Stumps

## Standard Dataset (Equal Weights)

|   Sample |   Feature x 1 |   Feature x 2 |   True Class y |   Initial Weight w (1) i |
|----------|---------------|---------------|----------------|--------------------------|
|        1 |             1 |             3 |             +1 |                      0.2 |
|        2 |             2 |             2 |             -1 |                      0.2 |
|        3 |             3 |             1 |             +1 |                      0.2 |
|        4 |             3 |             3 |             -1 |                      0.2 |
|        5 |             2 |             1 |             +1 |                      0.2 |

First Decision Stump Rule:

'If x 1 < 2, predict - 1, otherwise predict +1'

Misclassified Samples:

1, 2, 4

Weighted Error:

glyph[epsilon1] 1 = 0 . 6


<!-- page: 9 -->


## Updated Weighted Dataset After First Stump

## New Weights After First Iteration

|   Sample |   Feature x 1 |   Feature x 2 |   True Class y |   Updated Weight w (2) i |
|----------|---------------|---------------|----------------|--------------------------|
|        1 |             1 |             3 |             +1 |                     0.33 |
|        2 |             2 |             2 |             -1 |                     0.33 |
|        3 |             3 |             1 |             +1 |                     0.1  |
|        4 |             3 |             3 |             -1 |                     0.33 |
|        5 |             2 |             1 |             +1 |                     0.1  |

## Impact on the Next Stump:

Misclassified samples now have a higher weight.

The next decision stump prioritizes reducing errors on these high-weight samples.

The process continues iteratively, refining the model.


<!-- page: 10 -->


## Weighted Gini Impurity Calculation

## Weighted Gini Impurity:

where W j is the total weight of samples in node j , and G j is the Gini impurity of node j , and for p c the probability of class c in a given node:

## Example Calculation:

•

Left Node: W L = 0 . 80 , G L = 0 . 50

Right Node: W R = 1 . 20 , G R = 0 .

30

The split with the lowest weighted Gini impurity is chosen.


<!-- page: 11 -->


## Why Are Weights Updated in AdaBoost?

Main Concept: AdaBoost adjusts the sample weights after each iteration to focus on most important errors (sort of attention mechanism).

Misclassified samples have their weight increased.

Correctly classified samples have their weight decreased.

α m controls this update based on the quality of the previous model.

If a model is unreliable, it has less impact on sample weights.

This ensures that only strong models influence future learning.


<!-- page: 12 -->


## Weight Update Formula

Main Concept : AdaBoost updates sample weights using the rule:

where:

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

glyph[negationslash]

If sample is misclassified ( y i = h m ( x i )), the weight will be increased by the update.

This forces the next model to focus on past errors .


<!-- page: 13 -->


## Effect of Quality (Informativeness) of Previous Model

## Main Concept

α m measures the quality of the previous model.

If the model was highly accurate (low error), then α m is large, and the weight update is significant.

If the model was close to random guessing (error ≈ 0 . 5), then α m ≈ 0, and weights remain almost unchanged.

This prevents giving too much importance to unreliable models.

## Explanation

If α m is large (previous model was good, i.e. informative):

For a correctly classified point, e -α m tends faster to 0.

For a misclassified point, e α m become large faster.

Extreme Example with α m = 5:

then e -5 ≈ 0 . 0067 (high weight reduction for a correct point).

then e 5 ≈ 148 (significant weight increase for a misclassified point).


<!-- page: 14 -->


## Number of Weak Models in AdaBoost

M is a hyperparameter in AdaBoost.

Too few models ( M is small) ⇒ Underfitting.

Too many models ( M is large) ⇒ Overfitting risk, longer training time.

Start with M = 50 or M = 100, and tune based on performance.

Use cross-validation to find the best number of weak learners.


<!-- page: 15 -->


## Roadmap

Adaboost

Gradient Boosting (GBM)

Extreme Gradient Boosting (XGBoost)


<!-- page: 16 -->


## Introduction to Gradient Boosting

Boosting algorithm based on gradient descent.

Iterative improvement of a weak model.

Used in regression and classification.


<!-- page: 17 -->


## How GBM Works

## Main Steps:

Model initialization: F 0 ( x ) = arg min c ∑ n i =1 L ( y i , c )

Compute pseudo-residuals:

Fit a weak learner h m ( x ) to these residuals.

Optimize the step size:

Update the model:


<!-- page: 18 -->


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


<!-- page: 19 -->


## Regularization in GBM vs AdaBoost

## Gradient Boosting (GBM):

Supports shrinkage (learning rate) to control the contribution of each new weak learner and prevent overfitting.

Uses subsampling (stochastic boosting) by training on a randomly selected subset of the data to improve generalization.

Applies tree constraints (max depth, min samples per leaf) and supports L1/L2 regularization on leaf values (e.g., XGBoost).

## AdaBoost:

Lacks an explicit learning rate to scale the influence of weak learners.

Does not perform random subsampling ; trains on the full dataset, only adjusting sample weights.

Typically uses decision stumps (depth-1 trees) but does not have built-in mechanisms to constrain deeper trees.

## Summary:

GBM optimizes the overall model using gradient-based updates.

AdaBoost naively minimizes errors by adjusting sample importance.


<!-- page: 20 -->


## Roadmap

Adaboost

Gradient Boosting (GBM)

Extreme Gradient Boosting (XGBoost)


<!-- page: 21 -->


## What is XGBoost?

XGBoost (eXtreme Gradient Boosting) is an optimized, scalable, and efficient gradient boosting algorithm.

Used for both classification and regression tasks.

Based on decision trees but improved with:

Gradient-based optimization

Regularization to prevent overfitting

Histogram-based split finding

Automatically handles missing values

Instead of predicting the actual target y , the tree learns the adjustments needed to bring the predictions closer to the correct values.


<!-- page: 22 -->


## GBM vs XGBoost: Key Differences

| Feature                     | GBM                              | XGBoost         |
|-----------------------------|----------------------------------|-----------------|
| Uses gradient only          | Gradient + Hessian               | Optimization    |
| Tries all thresholds (slow) | Histogram-based binning (faster) | Split Finding   |
| No built-in regularization  | L1 and L2 regularization         | Regularization  |
| Requires imputation         | Handles missing values           | Missing Values  |
| Hard to parallelize         | Optimized for parallel execution | Parallelization |
| Pre-pruning                 | Post-pruning with ( γ )          | Tree Pruning    |
| Medium datasets             | Optimized for large-scale data   | Scalability     |


<!-- page: 23 -->


## Summary of XGBoost Process

Initialize the model : Use the mean ( F 0 ) for regression or log-odds for classification.

Compute gradients and Hessians : First and second derivatives of the loss function.

Find the best split : Use histogram-based binning and compute split gain.

Build decision trees : Each tree corrects previous errors.

Apply regularization : Avoid overfitting with L1/L2 penalties.

Make final predictions : Convert log-odds to probabilities (classification) or sum up tree predictions (regression).


<!-- page: 24 -->


## Step 1: Initialize the Model

XGBoost starts with an initial prediction F 0 ( x ).

Regression: F 0 is the mean of the target values.

Binary Classification: F 0 is initialized using log-odds:

Example: If p = 0 . 3, then F 0 = log(0 . 4286) ≈ -0 . 847.

Final prediction: Convert log-odds to probability using the sigmoid function and classify based on a threshold (e.g., 0.5).


<!-- page: 25 -->


## Step 2: Compute Gradients and Hessians

To optimize the loss function, XGBoost uses a second-order Taylor approximation:

First-order derivative (Gradient):

Second-order derivative (Hessian):


<!-- page: 26 -->


## Step 3: Build Decision Trees by Finding the Best Splits

## Find the best feature j and threshold s that maximizes gain:

Instead of all possible thresholds, XGBoost uses a histogram-based approach .

Feature values are grouped into bins (default: 256 bins).

Select the split that maximizes the gain:

g i : First-order gradient of the loss function.

h i : Second-order derivative (Hessian).

g L , g R , g P : Gradient sums for left, right, and parent nodes.

h L , h R , h P : Hessian sums for left, right, and parent nodes.

λ : Regularization parameter.

γ : Complexity penalty for adding new splits (minimum gain).

Missing values are assigned to the branch that maximizes gain.


<!-- page: 27 -->


## Step 4: Build the Final (Intermediary) Model

Each tree corrects errors made by previous trees.

The prediction is updated iteratively:

where η is the learning rate and h m ( x ) is the new tree.


<!-- page: 28 -->


## Step 5: Regularization

XGBoost includes L1 and L2 regularization to prevent overfitting.

The regularized loss function:

## where:

λ controls L2 regularization (shrinks weights).

γ penalizes tree complexity (fewer leaves).

T is the number of leaves in the tree.


<!-- page: 29 -->


## Step 6: Make Final Prediction

The final prediction is made by summing the outputs of all trees.

For classification, apply the sigmoid function:

Convert to class labels using a threshold (e.g., 0.5):


<!-- page: 30 -->


## Comparison of Boosting Methods

| Feature                 | AdaBoost                              | XGBoost                                    | LightGBM                                             |
|-------------------------|---------------------------------------|--------------------------------------------|------------------------------------------------------|
| Tree Growth             | Depth-1 stumps                        | Depth-wise (level- wise)                   | Leaf-wise (splits most promising leaf)               |
| Split Finding           | Weighted in- stances                  | Histogram-based binning                    | GOSS + EFB (opti- mized for speed)                   |
| Parallelization         | Not parallel- friendly                | Partial paralleliza- tion                  | Highly optimized for parallel execution              |
| Speed                   | Slow                                  | Faster than GBM                            | Fastest (especially for large datasets)              |
| Memory Usage            | Low                                   | Moderate (stores histograms)               | Low (feature bundling reduces memory)                |
| Overfitting Risk        | High (very sen- sitive to noisy data) | Low (L1/L2 regular- ization, pruning)      | Higher (aggressive leaf-wise splitting)              |
| Missing Values Handling | Not handled au- tomatically           | Learns best split di- rection dynamically  | Similar to XGBoost, but sometimes more efficient     |
| Best For                | Simple, weak learners                 | Balanced per- formance, inter- pretability | Big data, high- dimensional sparse features March 2, |
