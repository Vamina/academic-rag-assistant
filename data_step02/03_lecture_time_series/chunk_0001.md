---
auteur du cours: Lina Faik
chunk_index: 1
document_dir: data_step01\03_lecture_time_series
page_end: 20
page_start: 1
source: data_step00/03_lecture_time_series.pdf
title: 03_lecture_time_series
---

## Time Series Analysis & Forecasting

Machine Learning 2

Author: Lina Faik

Date: May 2025

## 01. Introduction

## What Is a Time Series?

'A list of numbers relating to a particular activity, which is recorded at regular periods of time and then studied. Time series are typically used to study, for example, sales, orders, income, etc.:'

## What Is Time Series Forecasting?

Process of predicting future values or trends based on historical observations in a time series dataset.

It involves analyzing patterns, trends, and dependencies within the time series data to make predictions about future behavior.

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

## Time Series Statistics

## 02. Time Series Statistics

## Time Series Components

## A time series has 4 components:

-Trend: long-term movement or directionality of the time series

-Seasonality: periodic fluctuations or patterns that occur at regular intervals

-Cyclical : fluctuations not of a fixed period like seasonality but occur due to economic or business cycles

-Residual: irregular fluctuations, also known as noise

## Decomposition Models

To disentangle the various components (such as trend, seasonality, and irregular fluctuations) within the data, there are 2 common decomposition models:

-Additive Decomposition

-Multiplicative Decomposition

## Additive Decomposition

-Splits the time series into additive components: trend, seasonality, cyclical, and irregular.

-The observed data is assumed to be the sum of these components.

-Mathematically, it can be represented as Y_t = T_t + S_t + C_t + I_t where Y_t is the observed value at time at time t and T_t, S_T, C_t and I_t are the trend, seasonality, cyclical, and irregular components respectively.

## Multiplicative Decomposition

-Similar to additive decomposition but assumes that the components are multiplicative rather than additive.

-Mathematically, it can be represented as Y_t = T_t * S_t * C_t * I_t

-Often used when the magnitude of the seasonal fluctuations increases or decreases with the level of the series.

The magnitudes of the seasonal and residual values fluctuate with trend.

The magnitudes of the seasonal and residual values are independent of trend.

## Decomposition of additive time series

## Stationarity

A stationary time series is characterized by a consistent underlying system, exhibiting:

-Unchanging mean (no trend)

-Steady variance (no heteroscedasticity)

-Consistent autocorrelation structure

-Absence of periodic elements (no seasonality)

## Constant mean
