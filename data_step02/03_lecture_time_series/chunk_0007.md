---
auteur du cours: Lina Faik
chunk_index: 7
document_dir: data_step01\03_lecture_time_series
page_end: 81
page_start: 59
source: data_step00/03_lecture_time_series.pdf
title: 03_lecture_time_series
---

## Recurrent Neural Network

e.g. image classification

e.g. image captioning

e.g. sentiment analysis

e.g. machine translation

e.g. video classification

## Multi-step forecasts

## ❌ Limitations of traditional RNNs:

-Vanishing or exploding gradients especially with long sequences.

-Short-term memory: Standard RNN architectures have difficulty retaining information over long sequences, limiting their ability to capture long-term dependencies.

-Difficulty in capturing seasonality: RNNs may struggle to capture complex seasonal patterns present in time series data, especially if the seasonal cycles are irregular or have varying lengths.

-Training time: Computationally expensive and time-consuming, particularly with large datasets or complex architectures, making them less practical for real-time applications.

-Risk of overfitting

-Hyperparameter optimization: RNN require fine-tuning hyperparameters such as learning rate, batch size, and network architecture, which can be challenging and time-intensive.

LSTM and GRU architectures address these issues:

LSTM and GRU architectures address the vanishing gradient problem by incorporating specialized gating mechanisms that regulate the flow of information through the network.

These gates allow the models to selectively remember or forget information over long sequences, mitigating the issue of short-term memory and enabling the capture of long-term dependencies more effectively.

## Recommended reading

-Forecasting: Principles and Practice, by Rob J Hyndman and George Athanasopoulos

-Introduction to Time Series Analysis and Forecasting, by Douglas C. Montgomery, Cheryl L. Jennings, and Murat Kulahci

-Time Series Analysis: Forecasting and Control, by George E. P. Box, Gwilym M. Jenkins, and Gregory C. Reinsel

-Practical Time Series Forecasting: A Hands-On Guide, by Galit Shmueli, Kenneth C. Lichtendahl Jr., and Peter C. Bruce

-Python for Time Series Data Analysis, by Aileen Nielsen
