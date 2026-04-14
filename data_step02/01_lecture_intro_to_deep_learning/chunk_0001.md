---
auteur du cours: Lina Faik
chunk_index: 1
document_dir: data_step01\01_lecture_intro_to_deep_learning
page_end: 24
page_start: 1
source: data_step00/01_lecture_intro_to_deep_learning.pdf
title: 01_lecture_intro_to_deep_learning
---

## Introduction to Deep Learning

Machine Learning 2

## Introduction

## 01. Introduction

## What Is Deep Learning?

Subset of machine learning that uses artificial neural networks to mimic the way the human brain processes and learns from data.

It involves training algorithms called neural networks to learn from large amounts of labeled or unlabeled data.

## Where Does Deep Learning Stand in the AI Landscape?

Machine learning is a broader field that encompasses various techniques to enable computers to learn from data and make predictions or decisions without being explicitly programmed .

Deep learning specifically refers to neural networks with multiple layers (hence "deep"), allowing them to learn large amount of data.

## What Types of Tasks Is Deep Learning Used For?

## Computer Vision

Image recognition, object detection, image segmentation, and facial recognition, etc.

## Natural Language Processing (NLP)

## Speech Recognition and Synthesis

Translation, sentiment analysis, named entity recognition, text summarization, etc.

## Generative Models

Speech-to-text transcription, speaker recognition, voice assistants, etc.

## Time Series Analysis

Generative Adversarial Networks (GANs) for generating realistic images and Variational Autoencoders (VAEs) for generating diverse data samples.

Financial forecasting, weather prediction, anomaly detection in sensor data, and speech recognition

## Reinforcement Learning

Game playing, robotics, autonomous vehicle control, and resource management

## Graph Neural Networks

Social networks, biological networks, and recommendation systems

## 02. Fundamentals of Neural Network

## Neurons & Layers

## Activation Functions

A neuron is a fundamental unit within a neural network, inspired by biological neurons in the human brain.

Common activation functions include:

model = Sequential() model.add(Dense(32, input_dim= 364) model.add(Activation('tanh')) model.add(Dense(1)) model.add(Activate('sigmoid'))

## Forward Propagation

## Backpropagation & Gradient Descent

## Learning rate 02. Fundamentals of Neural Network

Too low

A small learning rate necessitates numerous updates before reaching the minimum point."

Right

The optimal learning rate quickly reaches the minimum point.

Too high

Excessive learning rates result in significant updates, potentially causing divergence in behavior.

## Learning rate

With a very high learning rate, the loss might oscillate wildly across epochs, showing erratic behavior with large fluctuations.

A very low learning rate may result in slow convergence, where the loss decreases gradually across epochs.

An appropriately adjusted learning rate typically results in a smooth and steady decrease in loss across epochs, indicating effective convergence towards the optimal solution.
