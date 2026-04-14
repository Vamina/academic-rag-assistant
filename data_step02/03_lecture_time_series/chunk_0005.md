---
auteur du cours: Lina Faik
chunk_index: 5
document_dir: data_step01\03_lecture_time_series
page_end: 53
page_start: 44
source: data_step00/03_lecture_time_series.pdf
title: 03_lecture_time_series
---

## ARIMA / SARIMA Assumptions

-Stationarity: Statistical properties such as mean, variance, and autocorrelation structure remain constant over time.

-Linearity: The relationships between the variables in the model are assumed to be linear.

-Independence, normality of errors and homoscedasticity: The errors or residuals of the model are assumed to be independent of each other (no correlation) and to follow a normal distribution with a mean of zero and constant variance.

-Absence of seasonal patterns: In SARIMA models, it is assumed that any seasonal patterns in the data have been adequately captured by the seasonal components of the model.

## ARIMA / SARIMA Parameters Selection

## Visual Inspection:

-Examine the time series plot to identify trends, seasonality, and any other patterns.

-Check for stationarity by observing whether the mean and variance appear to be constant over time.

## Autocorrelation and Partial Autocorrelation Analysis:

-Plot the ACF and PACF of the time series.

-Identify significant peaks to determine potential values for p and q.

-Rule of thumb: p + q ≤ 3.

## Grid search and automated model selection:

-Use a grid search approach to evaluate multiple combinations of parameters

-Fit models with different parameter combinations to the data.

-Evaluate the performance of each model and select the best one.

## Hands-On Session 1/2

## ML for Time Series Forecasting

## Machine Learning

Machine learning algorithms can be adapted for time series forecasting:

Feature Engineering: Features can be engineered from the time series data, such as lagged features, rolling window statistics, and date-time features (like hour of the day, day of the week).

Model Training: The prepared data is used to train the machine learning model.

Prediction: The trained model can then be used to make predictions on unseen data. The model uses the learned relationship between the features and the target variable to forecast future values.

Evaluation: The model's performance is evaluated using appropriate metrics like Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), etc.

Model Tuning: Hyperparameters of the model can be tuned to improve the model's performance.

## 1. Feature engineering:

This step convert the time series forecasting challenge into a supervised learning problem. the time series data is transformed into a tabular structure.

-Lag features

-Rolling window statistics

-Time-based features

-Exogenous variables
