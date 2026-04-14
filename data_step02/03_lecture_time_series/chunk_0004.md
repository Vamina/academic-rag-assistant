---
auteur du cours: Lina Faik
chunk_index: 4
document_dir: data_step01\03_lecture_time_series
page_end: 43
page_start: 39
source: data_step00/03_lecture_time_series.pdf
title: 03_lecture_time_series
---

## Autoregressive Moving Average (ARMA)

-Combines both autoregressive (AR) and moving average (MA) components to capture both the short-term dependencies among observations and the random fluctuations.

-It is denoted as ARMA(p, q), where 'p' represents the order of the autoregressive component and 'q' represents the order of the moving average component.

where φ_1, …, φ_p are the autoregressive coefficients, θ_1, …, θ_q are the moving average coefficients, and ε_t, …, ε_(t-q) are the error terms.

-Stationarity is a crucial assumption for accurate estimation and forecasting with ARMA models.

-Estimation of ARMA parameters involves methods such as maximum likelihood estimation or least squares estimation.

## Determining the order p of the AR model

-Utilize the partial autocorrelation plot and observe the 95% confidence interval. (This is often automated in contemporary software.)

-Select lag p where the partial autocorrelation becomes statistically insignificant for p+1 and beyond.

## Determining the order q of the MA model

-Refer to the autocorrelation plot and examine the 95% confidence interval. (This functionality is commonly included in modern software.)

-Identify lag q where the autocorrelation becomes statistically insignificant for q+1 and subsequent lags.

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

Differencing is a technique used in time series analysis to transform a non-stationary time series into a stationary one by computing the differences between consecutive observations.

-First-order differencing calculates the difference between each observation and its immediate predecessor.

-Higher-order differencing involves applying differencing repeatedly until stationarity is achieved.

## Seasonal Autoregressive Integrated Moving Average (SARIMA)

-SARIMA is an extension of the ARIMA model that incorporates seasonal components.

-Designed to handle time series data with both non-seasonal and seasonal patterns.

-SARIMA models are denoted as SARIMA(p, q, d)(P,D,Q)_s where:

-p, d, q are the non-seasonal AR, differencing, and MA orders, respectively

-P, Q, D are the seasonal AR, differencing, and MA orders, respectively.

-s represents the seasonal period (e.g., 12 for monthly data with yearly seasonality).

-SARIMA models are capable of capturing both short-term and long-term dependencies in the data, along with seasonal fluctuations.

-Estimation of SARIMA parameters involves methods such as maximum likelihood estimation or least squares estimation.
