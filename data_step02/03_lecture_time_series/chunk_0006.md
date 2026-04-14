---
auteur du cours: Lina Faik
chunk_index: 6
document_dir: data_step01\03_lecture_time_series
page_end: 70
page_start: 53
source: data_step00/03_lecture_time_series.pdf
title: 03_lecture_time_series
---

## 04. ML for Time Series Forecasting Machine Learning

## 1. Feature engineering:

This step convert the time series forecasting challenge into a supervised learning problem. the time series data is transformed into a tabular structure.

-Lag features

-Rolling window statistics

-Time-based features

-Exogenous variables

## -Lag features:

Create lag features by including past observations of the target variable as input features.

| Date | X |
|--------|-----|
| d_4 | X_4 |
| d_5 | X_5 |
| d_6 | X_6 |

| target | lag_m-1 | lag_m-2 | lag_m-3 |
|----------|-----------|-----------|-----------|
| X_4 | X_3 | X_2 | X_1 |
| X_5 | X_4 | X_3 | X_2 |
| X_6 | X_5 | X_4 | X_3 |

Compute rolling window statistics such as mean, median, standard deviation, minimum, and maximum over a fixed window size.

| target | X_mean_ y-1 | X_mean_ y-2 |
|----------|---------------|---------------|
| X_4 | | |
| X_5 | | |
| X_6 | | |

Include time-related features such as day of week, month, season, hour of day, or any other relevant time-related information.

## -Exogenous variables:

-Incorporate exogenous variables or external factors that may influence the target variable.

-Exogenous variables could include economic indicators, weather data, holidays, events, or any other relevant external factors.

Prediction: The trained model can then be used to make predictions on unseen data. The model uses the learned relationship between the features and the target variable to forecast future values.

Evaluation: The model's performance is evaluated using appropriate metrics like Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), etc.

## Feed-Forward Neural Network

## Recap - Recurrent Neural Networks (RNNs)

Recurrent Neural Networks (RNNs) are a type of neural network architecture designed to effectively model sequential data by maintaining a form of memory.

Unlike feedforward neural networks, where information flows in one direction from input to output, RNNs have connections that loop back on themselves, allowing them to exhibit temporal dynamics and capture dependencies across time steps.

RNNs are well-suited for tasks involving sequential data:

They can process input sequences of variable length

They can capture long-range dependencies between elements in the sequence.

## Recurrent Neural Network

e.g. image classification

e.g. image captioning

e.g. sentiment analysis

e.g. machine translation

e.g. video classification

## Multi-step forecasts
