---
auteur du cours: Lina Faik
chunk_index: 2
document_dir: data_step01\03_lecture_time_series
page_end: 28
page_start: 18
source: data_step00/03_lecture_time_series.pdf
title: 03_lecture_time_series
---

## Stationarity

A stationary time series is characterized by a consistent underlying system, exhibiting:

-Unchanging mean (no trend)

-Steady variance (no heteroscedasticity)

-Consistent autocorrelation structure

-Absence of periodic elements (no seasonality)

-Stationarity is a fundamental concept in time series analysis.

-It simplifies analysis because it allows for the application of many statistical techniques that assume constant properties.

-Many time series models, such as ARIMA, require stationarity for accurate estimation and forecasting.

-Techniques like differencing can be used to transform non-stationary series into stationary ones.

## Autocorrelation

-Autocorrelation measures the correlation between a time series and a lagged version of itself.

-Positive autocorrelation indicates that consecutive observations tend to have similar values, while negative autocorrelation suggests an inverse relationship.

-Autocorrelation can be assessed using the autocorrelation function (ACF), which displays correlation coefficients at different lags.

## Partial autocorrelation

-The Partial Autocorrelation Function (PACF) measures the correlation between two observations in a time series while accounting for the effect of other observations between them.

-It helps identify the direct relationship between observations at different lags after removing the effects of intermediate observations.

-Like the ACF, the PACF is typically visualized using a plot.

-Autocorrelation is a crucial concept in time series analysis, influencing model selection, forecasting accuracy, and the detection of underlying patterns.

-In a stationary time series, the autocorrelation structure remains consistent across the entire dataset.

-If autocorrelation maintains its constancy throughout the series, a straightforward transformation can effectively eliminate it.

-Such transformation proves valuable for numerous forecasting models.

## Non-Stationarity Detection

Identifying nonstationary time-series data can be achieved through various methods.

-Run-sequence plots

-Summary statistics

-Augmented Dickey-Fuller test

## Augmented Dickey-Fuller test

-Statistical test used to determine the stationarity of a time series.

-It assesses the presence of nonstationarity. The null hypothesis of the test is that the time series has a unit root, implying nonstationarity.

-If the p-value obtained from the test is less than a chosen significance level (e.g., 0.05), the null hypothesis is rejected, suggesting stationarity.

ADF test is commonly used in conjunction with other methods to confirm the stationarity of a time series before proceeding with modeling or analysis.
