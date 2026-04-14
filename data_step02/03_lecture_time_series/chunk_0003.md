---
auteur du cours: Lina Faik
chunk_index: 3
document_dir: data_step01\03_lecture_time_series
page_end: 38
page_start: 29
source: data_step00/03_lecture_time_series.pdf
title: 03_lecture_time_series
---

## Non-Stationary Data Transformation

Transforming non-stationary time-series data can be achieved through various methods:

Eliminate trend to achieve a constant mean.

Remove seasonality to eliminate periodic components.

Address heteroscedasticity by applying logarithmic transformations to ensure constant variance.

Use differencing to mitigate autocorrelation and maintain a constant structure.

It's common to apply multiple transformations to a single dataset to achieve stationarity.

## Autoregressive Models (AR)

-Class of time series models that use linear regression to predict future values based on past observations.

-In an AR model, the current value of the time series is a linear combination of its past values and a stochastic error term.

-Mathematically, an AR(p) model can be represented as

where φ_1, …, φ_p are the parameters of the model, and ε_t is white noise.

-The order of an AR model, denoted by p, specifies the number of past observations used to predict the current value.

-The coefficients (φ_1, …, φ_p) are estimated using methods such as least squares estimation or maximum likelihood estimation.

## Example

Suppose we have produced the PACF plot displayed on the right.

-We observe a solitary significant peak at lag 1.

-This indicates that all additional significant peaks in the ACF plot are accounted for by the peak at lag 1.

-Hence, our preference would be to select the AR(1) model.

-AR models are widely used for modeling and forecasting time series data. They are especially useful for short term forecasts.

-They can forecast up to p values.

-They are a fundamental component of more complex time series models like Autoregressive Integrated Moving Average (ARIMA) and Seasonal Autoregressive Integrated Moving Average (SARIMA).

## Moving Average Models (MA)

-A class of time series models used to forecast future values based on past forecast errors.

-In an MA model, the current value of the time series is a linear combination of the error terms from previous time periods. It is presumed that the noise at every point originates from a normal distribution with a mean of 0 and consistent variance.

-Mathematically, an MA(q) model can be represented as:

-Where μ is the mean of the series, θ_1, …, θ_q are the parameters of the model and ε_t, …, ε_(t-q) are the error terms.

-The order of an MA model q specifies the number of previous error terms included.

-The parameters (θ_1, …, θ_q) are estimated using methods such as least squares estimation or maximum likelihood estimation.

-MA models are useful for capturing short-term fluctuations and noise in time series data.

-Estimating MA parameters is more complex compared to AR models due to the unobservability of error terms. Consequently, iterative nonlinear fitting methods must be employed.

-They are often used in conjunction with Autoregressive (AR) models to form more complex models like Autoregressive Moving Average (ARMA) and Autoregressive Integrated Moving Average (ARIMA).
