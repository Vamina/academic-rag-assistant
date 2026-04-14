<!-- source_pdf: data_step00/03_lecture_time_series.pdf -->

<!-- page: 1 -->


## Time Series Analysis & Forecasting

Machine Learning 2

Author: Lina Faik

Date: May 2025


<!-- page: 2 -->


## Table of contents

|   01 | Introduction           |   04 | ML for Time Series Forecasting   |
|------|------------------------|------|----------------------------------|
|   02 | Time Series Statistics |   05 | Hands-On Session 2/2             |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A               |


<!-- page: 3 -->


## Table of contents

|   01 | Introduction           |   04 | ML for Time Series Forecasting   |
|------|------------------------|------|----------------------------------|
|   02 | Time Series Statistics |   05 | Hands-On Session 2/2             |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A               |


<!-- page: 4 -->


01

Introduction


<!-- page: 5 -->


## 01. Introduction

## What Is a Time Series?

'A list of numbers relating to a particular activity, which is recorded at regular periods of time and then studied. Time series are typically used to study, for example, sales, orders, income, etc.:'

Cambridge


<!-- page: 6 -->


## 01. Introduction

## What Is Time Series Forecasting?

Process of predicting future values or trends based on historical observations in a time series dataset.

It involves analyzing patterns, trends, and dependencies within the time series data to make predictions about future behavior.


<!-- page: 7 -->


## 01. Introduction

## What Is Time Series Forecasting?


<!-- page: 8 -->


## 01. Introduction

## What Are the Applications of Time Series?

## Demand Forecasting

Retail

Supply Chain Management

Hospitality

Healthcare

Transportation

## Financial Forecasting

Stock Market

Risk Management

Budgeting and Planning

Banking

## Energy Forecasting

Electricity Demand

Renewable Energy

Energy Trading

Energy Consumption

Grid Stability

## E-Commerce Forecasting

Sales Forecasting

Customer Segmentation

Inventory Management

Web Traffic

Marketing Campaign ROI


<!-- page: 9 -->


## Table of contents

|   01 | Introduction           |   04 | ML for Time Series Forecasting   |
|------|------------------------|------|----------------------------------|
|   02 | Time Series Statistics |   05 | Hands-On Session 2/2             |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A               |


<!-- page: 10 -->


02

## Time Series Statistics


<!-- page: 11 -->


## 02. Time Series Statistics

## Time Series Components

## A time series has 4 components:

-Trend: long-term movement or directionality of the time series

-Seasonality: periodic fluctuations or patterns that occur at regular intervals

-Cyclical : fluctuations not of a fixed period like seasonality but occur due to economic or business cycles

-Residual: irregular fluctuations, also known as noise


<!-- page: 12 -->


## 02. Time Series Statistics

## Time Series Components

Trend

Ciclicity

Seasonality


<!-- page: 13 -->


## 02. Time Series Statistics

## Decomposition Models

To disentangle the various components (such as trend, seasonality, and irregular fluctuations) within the data, there are 2 common decomposition models:

-Additive Decomposition

-Multiplicative Decomposition


<!-- page: 14 -->


## 02. Time Series Statistics

## Decomposition Models

## Additive Decomposition

-Splits the time series into additive components: trend, seasonality, cyclical, and irregular.

-The observed data is assumed to be the sum of these components.

-Mathematically, it can be represented as Y_t = T_t + S_t + C_t + I_t where Y_t is the observed value at time at time t and T_t, S_T, C_t and I_t are the trend, seasonality, cyclical, and irregular components respectively.


<!-- page: 15 -->


## 02. Time Series Statistics

## Decomposition Models

## Multiplicative Decomposition

-Similar to additive decomposition but assumes that the components are multiplicative rather than additive.

-Mathematically, it can be represented as Y_t = T_t * S_t * C_t * I_t

-Often used when the magnitude of the seasonal fluctuations increases or decreases with the level of the series.


<!-- page: 16 -->


## 02. Time Series Statistics

## Decomposition Models

The magnitudes of the seasonal and residual values fluctuate with trend.

The magnitudes of the seasonal and residual values are independent of trend.


<!-- page: 17 -->


## 02. Time Series Statistics

## Decomposition Models

## Decomposition of additive time series


<!-- page: 18 -->


## 02. Time Series Statistics

## Stationarity

A stationary time series is characterized by a consistent underlying system, exhibiting:

-Unchanging mean (no trend)

-Steady variance (no heteroscedasticity)

-Consistent autocorrelation structure

-Absence of periodic elements (no seasonality)


<!-- page: 19 -->


## 02. Time Series Statistics Stationarity


<!-- page: 20 -->


## 02. Time Series Statistics

## Stationarity

## Constant mean

## Constant variance


<!-- page: 21 -->


## 02. Time Series Statistics

## Stationarity

-Stationarity is a fundamental concept in time series analysis.

-It simplifies analysis because it allows for the application of many statistical techniques that assume constant properties.

-Many time series models, such as ARIMA, require stationarity for accurate estimation and forecasting.

-Techniques like differencing can be used to transform non-stationary series into stationary ones.


<!-- page: 22 -->


## 02. Time Series Statistics

## Autocorrelation

## Autocorrelation

-Autocorrelation measures the correlation between a time series and a lagged version of itself.

-Positive autocorrelation indicates that consecutive observations tend to have similar values, while negative autocorrelation suggests an inverse relationship.

-Autocorrelation can be assessed using the autocorrelation function (ACF), which displays correlation coefficients at different lags.

## Autocorrelation

## PartialAutocorrelation


<!-- page: 23 -->


## 02. Time Series Statistics

## Autocorrelation

## Partial autocorrelation

-The Partial Autocorrelation Function (PACF) measures the correlation between two observations in a time series while accounting for the effect of other observations between them.

-It helps identify the direct relationship between observations at different lags after removing the effects of intermediate observations.

-Like the ACF, the PACF is typically visualized using a plot.

## Autocorrelation

## PartialAutocorrelation


<!-- page: 24 -->


## 02. Time Series Statistics

## Autocorrelation

-Autocorrelation is a crucial concept in time series analysis, influencing model selection, forecasting accuracy, and the detection of underlying patterns.

-In a stationary time series, the autocorrelation structure remains consistent across the entire dataset.

-If autocorrelation maintains its constancy throughout the series, a straightforward transformation can effectively eliminate it.

-Such transformation proves valuable for numerous forecasting models.


<!-- page: 25 -->


## 02. Time Series Statistics

## Autocorrelation

## NO autocorrelation

## WITH autocorrelation


<!-- page: 26 -->


## 02. Time Series Statistics

## Non-Stationarity Detection

Identifying nonstationary time-series data can be achieved through various methods.

-Run-sequence plots

-Summary statistics

-Augmented Dickey-Fuller test


<!-- page: 27 -->


## 02. Time Series Statistics

## Non-Stationarity Detection

## Augmented Dickey-Fuller test

-Statistical test used to determine the stationarity of a time series.

-It assesses the presence of nonstationarity. The null hypothesis of the test is that the time series has a unit root, implying nonstationarity.

-If the p-value obtained from the test is less than a chosen significance level (e.g., 0.05), the null hypothesis is rejected, suggesting stationarity.

ADF test is commonly used in conjunction with other methods to confirm the stationarity of a time series before proceeding with modeling or analysis.


<!-- page: 28 -->


## 02. Time Series Statistics

## Non-Stationary Data Transformation

Transforming non-stationary time-series data can be achieved through various methods:

Eliminate trend to achieve a constant mean.

Remove seasonality to eliminate periodic components.

Address heteroscedasticity by applying logarithmic transformations to ensure constant variance.

Use differencing to mitigate autocorrelation and maintain a constant structure.

It's common to apply multiple transformations to a single dataset to achieve stationarity.


<!-- page: 29 -->


## 02. Time Series Statistics

## Non-Stationary Data Transformation

Eliminate trend to achieve a constant mean.

Remove seasonality to eliminate periodic components.


<!-- page: 30 -->


series

250

200

150

100

50

## 02. Time Series Statistics

## Non-Stationary Data Transformation

Trend time

Seasonality

40

60

time

20

40

60

80

100

series

3

1

0

0

20

80

100


<!-- page: 31 -->


## 02. Time Series Statistics

## Non-Stationary Data Transformation

Address heteroscedasticity by applying logarithmic transformations to ensure constant variance.


<!-- page: 32 -->


## 02. Time Series Statistics

## Non-Stationary Data Transformation

Use differencing to mitigate autocorrelation and maintain a constant structure.


<!-- page: 33 -->


## 02. Time Series Statistics

## Autoregressive Models (AR)

-Class of time series models that use linear regression to predict future values based on past observations.

-In an AR model, the current value of the time series is a linear combination of its past values and a stochastic error term.

-Mathematically, an AR(p) model can be represented as

where φ_1, …, φ_p are the parameters of the model, and ε_t is white noise.

-The order of an AR model, denoted by p, specifies the number of past observations used to predict the current value.

-The coefficients (φ_1, …, φ_p) are estimated using methods such as least squares estimation or maximum likelihood estimation.


<!-- page: 34 -->


## 02. Time Series Statistics

## Autoregressive Models (AR)

## Example

Suppose we have produced the PACF plot displayed on the right.

-We observe a solitary significant peak at lag 1.

-This indicates that all additional significant peaks in the ACF plot are accounted for by the peak at lag 1.

-Hence, our preference would be to select the AR(1) model.


<!-- page: 35 -->


## 02. Time Series Statistics

## Autoregressive Models (AR)

-AR models are widely used for modeling and forecasting time series data. They are especially useful for short term forecasts.

-They can forecast up to p values.

-They are a fundamental component of more complex time series models like Autoregressive Integrated Moving Average (ARIMA) and Seasonal Autoregressive Integrated Moving Average (SARIMA).


<!-- page: 36 -->


## 02. Time Series Statistics

## Moving Average Models (MA)

-A class of time series models used to forecast future values based on past forecast errors.

-In an MA model, the current value of the time series is a linear combination of the error terms from previous time periods. It is presumed that the noise at every point originates from a normal distribution with a mean of 0 and consistent variance.

-Mathematically, an MA(q) model can be represented as:

-Where μ is the mean of the series, θ_1, …, θ_q  are the parameters of the model and ε_t, …, ε_(t-q) are the error terms.

-The order of an MA model q specifies the number of previous error terms included.

-The parameters (θ_1, …, θ_q) are estimated using methods such as least squares estimation or maximum likelihood estimation.


<!-- page: 37 -->


## 02. Time Series Statistics

## Moving Average Models (MA)

-MA models are useful for capturing short-term fluctuations and noise in time series data.

-Estimating MA parameters is more complex compared to AR models due to the unobservability of error terms. Consequently, iterative nonlinear fitting methods must be employed.

-They are often used in conjunction with Autoregressive (AR) models to form more complex models like Autoregressive Moving Average (ARMA) and Autoregressive Integrated Moving Average (ARIMA).


<!-- page: 38 -->


## 02. Time Series Statistics

## Autoregressive Moving Average (ARMA)

-Combines both autoregressive (AR) and moving average (MA) components to capture both the short-term dependencies among observations and the random fluctuations.

-It is denoted as ARMA(p, q), where 'p' represents the order of the autoregressive component and 'q' represents the order of the moving average component.

-Mathematically, an MA(q) model can be represented as:

where φ_1, …, φ_p are the autoregressive coefficients, θ_1, …, θ_q are the moving average coefficients, and ε_t, …, ε_(t-q) are the error terms.

-Stationarity is a crucial assumption for accurate estimation and forecasting with ARMA models.

-Estimation of ARMA parameters involves methods such as maximum likelihood estimation or least squares estimation.


<!-- page: 39 -->


## 02. Time Series Statistics

## Autoregressive Moving Average (ARMA)

## Determining the order p of the AR model

-Utilize the partial autocorrelation plot and observe the 95% confidence interval. (This is often automated in contemporary software.)

-Select lag p where the partial autocorrelation becomes statistically insignificant for p+1 and beyond.

## Determining the order q of the MA model

-Refer to the autocorrelation plot and examine the 95% confidence interval. (This functionality is commonly included in modern software.)

-Identify lag q where the autocorrelation becomes statistically insignificant for q+1 and subsequent lags.


<!-- page: 40 -->


## 02. Time Series Statistics

## Autoregressive Integrated Moving Average (ARIMA)

-Widely used time series forecasting model that combines 3 components:

-autoregressive (AR)

-differencing (I)

-moving average (MA)

-Suitable for time series data with trends and/or seasonal patterns.

-ARIMA models are denoted as ARIMA(p,d,q), where:

-p represents the order of the autoregressive component.

-d represents the degree of differencing required to make the series stationary.

-q represents the order of the moving average component.

-Estimation of ARIMA parameters involves methods such as maximum likelihood estimation or least squares estimation.


<!-- page: 41 -->


## 02. Time Series Statistics

## Autoregressive Integrated Moving Average (ARIMA)

Differencing is a technique used in time series analysis to transform a non-stationary time series into a stationary one by computing the differences between consecutive observations.

-First-order differencing calculates the difference between each observation and its immediate predecessor.

-Higher-order differencing involves applying differencing repeatedly until stationarity is achieved.


<!-- page: 42 -->


## 02. Time Series Statistics

## Seasonal Autoregressive Integrated Moving Average (SARIMA)

-SARIMA is an extension of the ARIMA model that incorporates seasonal components.

-Designed to handle time series data with both non-seasonal and seasonal patterns.

-SARIMA models are denoted as SARIMA(p, q, d)(P,D,Q)_s where:

-p, d, q are the non-seasonal AR, differencing, and MA orders, respectively

-P, Q, D  are the seasonal AR, differencing, and MA orders, respectively.

-s represents the seasonal period (e.g., 12 for monthly data with yearly seasonality).

-SARIMA models are capable of capturing both short-term and long-term dependencies in the data, along with seasonal fluctuations.

-Estimation of SARIMA parameters involves methods such as maximum likelihood estimation or least squares estimation.


<!-- page: 43 -->


## 02. Time Series Statistics

## ARIMA / SARIMA Assumptions

-Stationarity: Statistical properties such as mean, variance, and autocorrelation structure remain constant over time.

-Linearity: The relationships between the variables in the model are assumed to be linear.

-Independence, normality of errors and homoscedasticity: The errors or residuals of the model are assumed to be independent of each other (no correlation) and to follow a normal distribution with a mean of zero and constant variance.

-Absence of seasonal patterns: In SARIMA models, it is assumed that any seasonal patterns in the data have been adequately captured by the seasonal components of the model.


<!-- page: 44 -->


## 02. Time Series Statistics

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


<!-- page: 45 -->


Break


<!-- page: 46 -->


## Table of contents

|   01 | Introduction           |   04 | ML for Time Series Forecasting   |
|------|------------------------|------|----------------------------------|
|   02 | Time Series Statistics |   05 | Hands-On Session 2/2             |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A               |


<!-- page: 47 -->


03

## Hands-On Session 1/2


<!-- page: 48 -->


## 03. Hands-On Session 1/2

Link to the notebook


<!-- page: 49 -->


## Table of contents

|   01 | Introduction           |   04 | ML for Time Series Forecasting   |
|------|------------------------|------|----------------------------------|
|   02 | Time Series Statistics |   05 | Hands-On Session 2/2             |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A               |


<!-- page: 50 -->


04

## ML for Time Series Forecasting


<!-- page: 51 -->


## 04. ML for Time Series Forecasting

## Machine Learning

Machine learning algorithms can be adapted for time series forecasting:

Feature Engineering: Features can be engineered from the time series data, such as lagged features, rolling window statistics, and date-time features (like hour of the day, day of the week).

Model Training: The prepared data is used to train the machine learning model.

Prediction: The trained model can then be used to make predictions on unseen data. The model uses the learned relationship between the features and the target variable to forecast future values.

Evaluation: The model's performance is evaluated using appropriate metrics like Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), etc.

Model Tuning: Hyperparameters of the model can be tuned to improve the model's performance.


<!-- page: 52 -->


## 04. ML for Time Series Forecasting Machine Learning

## 1. Feature engineering:

This step convert the time series forecasting challenge into a supervised learning problem. the time series data is transformed into a tabular structure.

-Lag features

-Rolling window statistics

-Time-based features

-Exogenous variables


<!-- page: 53 -->


## 04. ML for Time Series Forecasting

## Machine Learning

## 1. Feature engineering:

This step convert the time series forecasting challenge into a supervised learning problem. the time series data is transformed into a tabular structure.

## -Lag features:

Create lag features by including past observations of the target variable as input features.

-Rolling window statistics

-Time-based features

-Exogenous variables

| Date   | X   |
|--------|-----|
| d_4    | X_4 |
| d_5    | X_5 |
| d_6    | X_6 |

| target   | lag_m-1   | lag_m-2   | lag_m-3   |
|----------|-----------|-----------|-----------|
| X_4      | X_3       | X_2       | X_1       |
| X_5      | X_4       | X_3       | X_2       |
| X_6      | X_5       | X_4       | X_3       |


<!-- page: 54 -->


## 04. ML for Time Series Forecasting

## Machine Learning

## 1. Feature engineering:

This step convert the time series forecasting challenge into a supervised learning problem. the time series data is transformed into a tabular structure.

-Lag features

-Rolling window statistics

Compute rolling window statistics such as mean, median, standard deviation, minimum, and maximum over a fixed window size.

-Time-based features

-Exogenous variables

| Date   | X   |
|--------|-----|
| d_4    | X_4 |
| d_5    | X_5 |
| d_6    | X_6 |

| target   | X_mean_ y-1   | X_mean_ y-2   |
|----------|---------------|---------------|
| X_4      |               |               |
| X_5      |               |               |
| X_6      |               |               |


<!-- page: 55 -->


## 04. ML for Time Series Forecasting

## Machine Learning

## 1. Feature engineering:

This step convert the time series forecasting challenge into a supervised learning problem. the time series data is transformed into a tabular structure.

-Lag features

-Rolling window statistics

-Time-based features

Include time-related features such as day of week, month, season, hour of day, or any other relevant time-related information.

-Exogenous variables


<!-- page: 56 -->


## 04. ML for Time Series Forecasting Machine Learning

## 1. Feature engineering:

This step convert the time series forecasting challenge into a supervised learning problem. the time series data is transformed into a tabular structure.

-Lag features

-Rolling window statistics

-Time-based features

## -Exogenous variables:

-Incorporate exogenous variables or external factors that may influence the target variable.

-Exogenous variables could include economic indicators, weather data, holidays, events, or any other relevant external factors.


<!-- page: 57 -->


## 04. ML for Time Series Forecasting

## Machine Learning

Machine learning algorithms can be adapted for time series forecasting:

Feature Engineering: Features can be engineered from the time series data, such as lagged features, rolling window statistics, and date-time features (like hour of the day, day of the week).

Model Training: The prepared data is used to train the machine learning model.

Prediction: The trained model can then be used to make predictions on unseen data. The model uses the learned relationship between the features and the target variable to forecast future values.

Evaluation: The model's performance is evaluated using appropriate metrics like Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), etc.

Model Tuning: Hyperparameters of the model can be tuned to improve the model's performance.


<!-- page: 58 -->


## 04. ML for Time Series Forecasting

## Feed-Forward Neural Network

## Recap - Recurrent Neural Networks (RNNs)

Recurrent Neural Networks (RNNs) are a type of neural network architecture designed to effectively model sequential data by maintaining a form of memory.

Unlike feedforward neural networks, where information flows in one direction from input to output, RNNs have connections that loop back on themselves, allowing them to exhibit temporal dynamics and capture dependencies across time steps.

RNNs are well-suited for tasks involving sequential data:

They can process input sequences of variable length

They can capture long-range dependencies between elements in the sequence.

## Recurrent Neural Network


<!-- page: 59 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)

e.g. image classification

e.g. image captioning

e.g. sentiment analysis

e.g. machine translation

e.g. video classification


<!-- page: 60 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)

e.g. image classification

e.g. image captioning

e.g. machine translation

e.g. video classification


<!-- page: 61 -->


## 04. ML for Time Series Forecasting


<!-- page: 62 -->


## 04. ML for Time Series Forecasting


<!-- page: 63 -->


## 04. ML for Time Series Forecasting


<!-- page: 64 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)


<!-- page: 65 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)


<!-- page: 66 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)


<!-- page: 67 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)


<!-- page: 68 -->


## 04. ML for Time Series Forecasting


<!-- page: 69 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)

## Multi-step forecasts


<!-- page: 70 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)

## ❌ Limitations of traditional RNNs:

-Vanishing or exploding gradients especially with long sequences.

-Short-term memory: Standard RNN architectures have difficulty retaining information over long sequences, limiting their ability to capture long-term dependencies.

-Difficulty in capturing seasonality: RNNs may struggle to capture complex seasonal patterns present in time series data, especially if the seasonal cycles are irregular or have varying lengths.

-Training time: Computationally expensive and time-consuming, particularly with large datasets or complex architectures, making them less practical for real-time applications.

-Risk of overfitting

-Hyperparameter optimization: RNN require fine-tuning hyperparameters such as learning rate, batch size, and network architecture, which can be challenging and time-intensive.


<!-- page: 71 -->


## 04. ML for Time Series Forecasting

## Recap - Recurrent Neural Networks (RNNs)

LSTM and GRU architectures address these issues:

LSTM and GRU architectures address the vanishing gradient problem by incorporating specialized gating mechanisms that regulate the flow of information through the network.

These gates allow the models to selectively remember or forget information over long sequences, mitigating the issue of short-term memory and enabling the capture of long-term dependencies more effectively.


<!-- page: 72 -->


## Table of contents

|   01 | Introduction           |   04 | ML for Time Series Forecasting   |
|------|------------------------|------|----------------------------------|
|   02 | Time Series Statistics |   05 | Hands-On Session 2/2             |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A               |


<!-- page: 73 -->


Break


<!-- page: 74 -->


05

## Hands-On Session 2/2


<!-- page: 75 -->


## 05. Hands-On Session 2/2

Link to the notebook


<!-- page: 76 -->


## Table of contents

|   01 | Introduction           |   04 | ML for Time Series Forecasting   |
|------|------------------------|------|----------------------------------|
|   02 | Time Series Statistics |   05 | Hands-On Session 2/2             |
|   03 | Hands-On Session 1/2   |   06 | Conclusion and Q&A               |


<!-- page: 77 -->



<!-- page: 78 -->


05

Conclusion


<!-- page: 79 -->


Appendix


<!-- page: 80 -->


## Appendix

## Recommended reading

-Forecasting: Principles and Practice, by Rob J Hyndman and George Athanasopoulos

-Introduction to Time Series Analysis and Forecasting, by Douglas C. Montgomery, Cheryl L. Jennings, and Murat Kulahci

-Time Series Analysis: Forecasting and Control, by George E. P. Box, Gwilym M. Jenkins, and Gregory C. Reinsel

-Practical Time Series Forecasting: A Hands-On Guide, by Galit Shmueli, Kenneth C. Lichtendahl Jr., and Peter C. Bruce

-Python for Time Series Data Analysis, by Aileen Nielsen


<!-- page: 81 -->


Thank you!
