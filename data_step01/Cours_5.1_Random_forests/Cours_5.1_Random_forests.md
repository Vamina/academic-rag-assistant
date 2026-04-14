<!-- source_pdf: data_step00/Cours_5.1_Random_forests.pdf -->

<!-- page: 1 -->


## Lecture: Random Forests

Alexis BOGROFF

Course on Supervised Learning Problems @Paris1 Panth´ eon-Sorbonne

June 7, 2025


<!-- page: 2 -->


## Introduction to Random Forests

Random Forest is an ensemble learning method.

It builds multiple decision trees and combines their outputs.

Used for both classification and regression tasks.

Helps reduce overfitting compared to a single decision tree.

Model from Breiman's original paper (2001)


<!-- page: 3 -->


## Difference Between a Decision Tree and Random Forest

## 1. Bootstrapping (Sampling with Replacement)

Generates multiple datasets of the same size as the original.

Each sample contains about 63.2% of unique data points.

## 2. Training Multiple Decision Trees

Each tree is trained independently on a different bootstrap sample.

## 3. Trees use a Random Set of Feature at Each Split

Instead of using all features, each split considers a random subset . √

Classification: Uses m = d features.

Regression: Uses m = d / 3 features.

## 4. Aggregation of Predictions

Classification: Uses majority voting among trees.

Regression: Averages predictions from all trees.


<!-- page: 4 -->


## What is Bootstrap

## Bagging = B ootstrap Agg regat ing .

## Bootstrap

Given dataset D = { ( x 1 , y 1 ) , ..., ( x n , y n ) } .

Create B bootstrap samples D b (same size than D), by sampling with replacement.

Each bootstrap sample contains approximately 63 . 2% unique samples.

Reminder: ( 1 -1 n ) n ≈ e -1 as n →∞ , which explains the sampling probability.

These 37% are used as Out-of-Bag (OOB) data to provide an unbaised estimate of the model errors.


<!-- page: 5 -->


## What is Aggregating

## Aggregating

This aggregation is the mechanism to compute the overall prediction of the model by combining the independent predictions of each tree.

It reduces variance over a simple Tree model by averaging multiple independent models (same than financial porfolio risk minimisation).

Classification:

Majority Voting.

Regression:

Averaging.


<!-- page: 6 -->


## Decision Tree Construction in Random Forest

## Splitting Criteria:

Reminder of metrics:

For Classification: Gini Impurity G ( X ) = 1 -∑ C i =1 p 2 i

For Regression: Mean Squared Error MSE = 1 n ∑ n i =1 ( y i -¯ y ) 2

Random Feature Selection:

Each node considers only a random subset of m features.

This reduces the correlation between trees, improving generalization. √

For Classification: m = d

For Regression: m = d 3


<!-- page: 7 -->


## Feature Importance in Random Forest

Mean Decrease in Impurity (MDI)


<!-- page: 8 -->


## Where Random Forest Shines

## Conditions for Optimal Performance:

The data is structured (tabular)

It contains both numerical and categorical features.

There are many features , which may have weak individual predictive power.

There are complex feature interactions , but deep learning would be overkill.

The data is of small to medium size.

The data is noisy or have missing values.


<!-- page: 9 -->


## Random Forest and Dataset Size

## Best Suited for Small to Medium-Sized Datasets:

Scalability and Training Time: Handles moderately large datasets, but computational and memory demands increase significantly with size.

Interpretability: Ideal for smaller datasets where feature importance scores provide actionable insights.

Data Requirements: Performs well with limited data by combining weak signals into strong predictions, unlike deep learning which requires large datasets.

## Caution:

For very large datasets, consider alternatives like Gradient Boosted Trees (e.g., XGBoost, LightGBM) or Deep Learning .


<!-- page: 10 -->


## Why Businesses Rarely Use Random Forest in Production

## Challenges in Business Adoption:

Interpretability Requirements: Businesses prefer models like Logistic Regression that provide clear decision rules.

Computational Costs: Random Forest is slow for large datasets, making XGBoost or LightGBM better alternatives.

Deployment Complexity: Requires more memory and processing power compared to simpler models.

Regulatory Concerns: Industries like finance and healthcare need transparent models to comply with regulations.

Preference for Simplicity: Businesses often prioritize models that are easy to maintain and explain to stakeholders.


<!-- page: 11 -->


## Where Random Forest is Most Practical

## RF is commonly used in:

Exploratory Analysis: Identifying important features before using simpler models.

Research and Prototyping: Initial modeling before transitioning to more interpretable models for production.

Backend Systems: Fraud detection, risk assessment, and anomaly detection where explanations are less critical.

Takeaway: RF is powerful but often replaced by simpler or more efficient models in production settings.


<!-- page: 12 -->


## Comparison with Previous Classification Models

## Key Comparison:

| Aspect               | Logistic Regression   | KNN              | Random Forest     |
|----------------------|-----------------------|------------------|-------------------|
| Data Type            | Num/Categ             | Num/Categ        | Num/Categ         |
| Interpretability     | High                  | Low              | Medium            |
| Overfitting Risk     | Low if Regularized    | Depends on K     | Low               |
| Computational Cost   | Low                   | High (Inference) | Medium (Training) |
| Handles Missing Data | No                    | No               | Yes               |
| Non-Linearity        | No                    | Yes              | Yes               |
| Large Datasets       | Good                  | Bad              | Average           |
| Feature Importance   | Yes                   | No               | Yes               |
