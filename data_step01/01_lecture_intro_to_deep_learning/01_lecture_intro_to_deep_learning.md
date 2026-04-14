<!-- source_pdf: data_step00/01_lecture_intro_to_deep_learning.pdf -->

<!-- page: 1 -->


## Introduction to Deep Learning

Machine Learning 2


<!-- page: 2 -->


01

02

03

## Table of contents

Introduction

Fundamentals of

Neural Networks

Hands-On Session 1/2

|   04 | Deep Learning Architectures   |
|------|-------------------------------|
|   05 | Hands-On Session 2/2          |
|   06 | Conclusion and Q&A            |


<!-- page: 3 -->


## Table of contents

|   01 | Introduction                    |   04 | Deep Learning Architectures   |
|------|---------------------------------|------|-------------------------------|
|   02 | Fundamentals of Neural Networks |   05 | Hands-On Session 2/2          |
|   03 | Hands-On Session 1/2            |   06 | Conclusion and Q&A            |


<!-- page: 4 -->


01

## Introduction


<!-- page: 5 -->


## 01. Introduction

## What Is Deep Learning?

Subset of machine learning that uses artificial neural networks to mimic the way the human brain processes and learns from data.

It involves training algorithms called neural networks to learn from large amounts of labeled or unlabeled data.


<!-- page: 6 -->


## 01. Introduction

## Where Does Deep Learning Stand in the AI Landscape?

Machine learning is a broader field that encompasses various techniques to enable computers to learn from data and make predictions or decisions without being explicitly programmed .

Deep learning specifically refers to neural networks with multiple layers (hence "deep"), allowing them to learn large amount of data.


<!-- page: 7 -->


## 01. Introduction

## What Types of Tasks Is Deep Learning Used For?


<!-- page: 8 -->


## 01. Introduction

## What Types of Tasks Is Deep Learning Used For?


<!-- page: 9 -->


01. Introduction

## What Types of Tasks Is Deep Learning Used For?


<!-- page: 10 -->


## 01. Introduction

## What Types of Tasks Is Deep Learning Used For?


<!-- page: 11 -->


## 01. Introduction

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


<!-- page: 12 -->


## Table of contents

|   01 | Introduction                    |   04 | Deep Learning Architectures   |
|------|---------------------------------|------|-------------------------------|
|   02 | Fundamentals of Neural Networks |   05 | Hands-On Session 2/2          |
|   03 | Hands-On Session 1/2            |   06 | Conclusion and Q&A            |


<!-- page: 13 -->


02

Fundamentals of Neural Networks


<!-- page: 14 -->


## 02. Fundamentals of Neural Network

## Neurons & Layers

neuron


<!-- page: 15 -->


## 02. Fundamentals of Neural Network

## Activation Functions

A neuron is a fundamental unit within a neural network, inspired by biological neurons in the human brain.


<!-- page: 16 -->


## 02. Fundamentals of Neural Network

## Activation Functions

Common activation functions include:


<!-- page: 17 -->


## 02. Fundamentals of Neural Network

## Activation Functions

model = Sequential() model.add(Dense(32, input_dim= 364) model.add(Activation('tanh')) model.add(Dense(1)) model.add(Activate('sigmoid'))


<!-- page: 18 -->


## 02. Fundamentals of Neural Network

## Forward Propagation


<!-- page: 19 -->


## 02. Fundamentals of Neural Network

## Backpropagation & Gradient Descent


<!-- page: 20 -->


## 02. Fundamentals of Neural Network

## Backpropagation & Gradient Descent


<!-- page: 21 -->


## 02. Fundamentals of Neural Network

## Backpropagation & Gradient Descent


<!-- page: 22 -->


## Learning rate 02. Fundamentals of Neural Network

Too low

A small learning rate necessitates numerous updates before reaching the minimum point."

Right

The optimal learning rate quickly reaches the minimum point.

Too high

Excessive learning rates result in significant updates, potentially causing divergence in behavior.


<!-- page: 23 -->


## 02. Fundamentals of Neural Network

## Learning rate

With a very high learning rate, the loss might oscillate wildly across epochs, showing erratic behavior with large fluctuations.

A very low learning rate may result in slow convergence, where the loss decreases gradually across epochs.

An appropriately adjusted learning rate typically results in a smooth and steady decrease in loss across epochs, indicating effective convergence towards the optimal solution.


<!-- page: 24 -->


## 02. Fundamentals of Neural Network

## Optimizers

Optimizers are used to update the parameters (weights and biases) of a neural network during training in order to minimize the loss function and improve the model's performance.

-Stochastic Gradient Descent (SGD)

-RMSProp (Root Mean Square Propagation)

-AdaGrad (Adaptive Gradient Algorithm)

-Adam (Adaptive Moment Estimation)


<!-- page: 25 -->


## 02. Fundamentals of Neural Network

## Optimizers

model = Sequential() model.add(Dense(32, input_dim= 364) model.add(Activation('tanh')) model.add(Dense(1)) model.add(Activate('softmax')) model.compile( loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'] )


<!-- page: 26 -->


## 02. Fundamentals of Neural Network

## Regularization

Regularization techniques are methods used to prevent overfitting, a phenomenon where a model learns to memorize the training data excessively without generalizing well to unseen data.


<!-- page: 27 -->


## 02. Fundamentals of Neural Network

## Regularization

Regularization techniques introduce constraints or penalties during the training process to encourage simpler models that generalize better.

## ✓ L2 Regularization (Ridge):

-It adds a penalty term to the loss function that is proportional to the square of the weights.

-It discourages large weights and thus helps in preventing overfitting by penalizing overly complex models.

## ✓ L1 Regularization (Lasso):

-It adds a penalty term to the loss function that is proportional to the absolute value of the weights.

-It encourages sparsity in the weight matrix, leading to some weights being exactly zero and thus feature selection.

## ✓ Elastic Net Regularization:

-It combines both L1 and L2 penalties in the loss function.


<!-- page: 28 -->


## 02. Fundamentals of Neural Network

## Regularization

## ✓ Early Stopping:

-Training  is stopped when the performance of the model on a validation set starts to degrade.

-It prevents the model from overfitting by halting the training process before it starts to memorize the noise in the training data.

## ✓ Dropout:

-Randomly selected neurons are ignored during training with a certain probability.

-It prevents co-adaptation of neurons and encourages the network to learn more robust features.

## ✓ Batch Normalization:

-It normalizes the activations of each layer to have zero mean and unit variance.

-It accelerates training and improves model stability by reducing internal covariate shift.


<!-- page: 29 -->


Break


<!-- page: 30 -->


## Table of contents

|   01 | Introduction                    |   04 | Deep Learning Architectures   |
|------|---------------------------------|------|-------------------------------|
|   02 | Fundamentals of Neural Networks |   05 | Hands-On Session 2/2          |
|   03 | Hands-On Session 1/2            |   06 | Conclusion and Q&A            |


<!-- page: 31 -->


03

## Hands-On Session 1/2


<!-- page: 32 -->


## 03. Hands-On Session 1/2

Link to the notebook


<!-- page: 33 -->


01

02

03

## Table of contents

Introduction

Fundamentals of

Neural Networks

Hands-On Session 1/2

|   04 | Deep Learning Architectures   |
|------|-------------------------------|
|   05 | Hands-On Session 2/2          |
|   06 | Conclusion and Q&A            |


<!-- page: 34 -->


04

## Deep Learning Architectures

CNNs for Images and RNNs for Sequences


<!-- page: 35 -->


## 04. Deep Learning Architectures

## Convolutional Neural Networks (CNNs)

Convolutional Neural Networks (CNNs) are a class of deep neural networks primarily used for processing visual data such as images.

Key components of CNNs include:

Convolutional Layers

Pooling Layers

Fully Connected Layers


<!-- page: 36 -->


## 04. Deep Learning Architectures

## Convolutional Neural Networks (CNNs)

Convolutional layers are a fundamental building block of CNNs:

Imagecopyright:RukshanPramoditha


<!-- page: 37 -->


## 04. Deep Learning Architectures

## Convolutional Neural Networks (CNNs)

Pooling layers are another essential component of  CNNs:

|   2 |   2 |   7 |   3 |
|-----|-----|-----|-----|
|   9 |   4 |   6 |   1 |
|   8 |   5 |   2 |   4 |
|   3 |   1 |   2 |   6 |


<!-- page: 38 -->


## 04. Deep Learning Architectures

## Convolutional Neural Networks (CNNs)

Fully connected layers, also known as dense layers, are a type of layer commonly used in neural networks, including convolutional neural networks (CNNs).


<!-- page: 39 -->


## 04. Deep Learning Architectures

## Convolutional Neural Networks (CNNs)

CNNs have achieved remarkable success in various computer vision tasks, including image classification, object detection, and image segmentation.

Here are some famous CNN-architectures:

-LeNet-5: One of the earliest and most widely known CNN architectures introduced in 1998 and is primarily used for handwritten and machine-printed character recognition.

-AlexNet: AlexNet competed in the ImageNet Large Scale Visual Recognition Challenge in 2012.

-VGG (VGG16 and VGG19): VGG stands for Visual Geometry Group. It is a standard deep Convolutional Neural Network (CNN) architecture with multiple layers. VGG16 and VGG19 consist of 16 and 19 convolutional layers respectively (2014)


<!-- page: 40 -->


## 04. Deep Learning Architectures

## Convolutional Neural Networks (CNNs)

-GoogLeNet (Inception v1): Proposed by researchers at Google, it won the ImageNet Large Scale Visual Recognition Challenge in 2014. It introduced the concept of 'Inception Modules' that allow the network to choose between multiple convolutional filter sizes in each block.

-ResNet (Residual Network) : Proposed by researchers at Microsoft Research in 2015, it introduced the concept of 'Residual Blocks' that include shortcut skip connections to jump over some layers. This allows the training of much deeper neural networks without the problems caused by vanishing/exploding gradients.


<!-- page: 41 -->


## 04. Deep Learning Architectures

## Convolutional Neural Networks (CNNs)

Example: VGG-16


<!-- page: 42 -->


## 04. Deep Learning Architectures

## Recurrent Neural Networks (RNNs)

Recurrent Neural Networks (RNNs) are a type of neural network architecture designed to effectively model sequential data by maintaining a form of memory.

Unlike feedforward neural networks, where information flows in one direction from input to output, RNNs have connections that loop back on themselves, allowing them to exhibit temporal dynamics and capture dependencies across time steps.

RNNs are well-suited for tasks involving sequential data:

They can process input sequences of variable length

They can capture long-range dependencies between elements in the sequence.

## Feed-Forward Neural Network

## Recurrent Neural Network


<!-- page: 43 -->



<!-- page: 44 -->


## 04. Deep Learning Architectures

## Recurrent Neural Networks (RNNs)


<!-- page: 45 -->


## 04. Deep Learning Architectures

## Recurrent Neural Networks (RNNs)

RNN cells process sequential data by maintaining a hidden state that captures information from previous time steps. They suffer from the vanishing gradient problem, where gradients diminish rapidly as they propagate back through time during training.

LSTM (Long Short-Term Memory) and GRU (Gated Recurrent Unit) are specialized RNN architectures designed to address this issue and capture long-term dependencies.


<!-- page: 46 -->


Break


<!-- page: 47 -->


## Table of contents

|   01 | Introduction                    |   04 | Deep Learning Architectures   |
|------|---------------------------------|------|-------------------------------|
|   02 | Fundamentals of Neural Networks |   05 | Hands-On Session 2/2          |
|   03 | Hands-On Session 1/2            |   06 | Conclusion and Q&A            |


<!-- page: 48 -->


05

## Hands-On Session 2/2


<!-- page: 49 -->


## 05. Hands-On Session 2/2

Link to the notebook


<!-- page: 50 -->


## Table of contents

|   01 | Introduction                    |   04 | Deep Learning Architectures   |
|------|---------------------------------|------|-------------------------------|
|   02 | Fundamentals of Neural Networks |   05 | Hands-On Session 2/2          |
|   03 | Hands-On Session 1/2            |   06 | Conclusion and Q&A            |


<!-- page: 51 -->



<!-- page: 52 -->


05

Conclusion


<!-- page: 53 -->


## 05. Conclusion

## Why Deep Learning Now?

Better algorithm & understanding

Computing power (GPUs, TPUs, etc.)

Data with labels

Open source tools and models


<!-- page: 54 -->


Appendix


<!-- page: 55 -->


## Appendix

## Which Library To Use?

When deciding between Keras,  TensorFlow, and PyTorch, it's essential to understand their differences and consider your specific needs.

## Keras

-Excellent for quick prototyping, simple models, and beginners. It's widely used in industry applications.

-User-friendly, concise syntax, good documentation, and seamless integration with TensorFlow.

## ❌ Disadvantages

-Limited flexibility for custom model architectures.

## TensorFlow

-Strong ecosystem

-Official and third-party tools

-Widespread adoption.

## ❌ Disadvantages

-Steeper learning curve


<!-- page: 56 -->


## Appendix

## Which Library To Use?

## Pytorch

## Advantages

-Greater flexibility which makes it popular among researchers due to its flexibility and dynamic computation graphs.

-Better suited for custom models

-Strong community support

-Excellent debugging capabilities

## ❌ Disadvantages

-Steeper learning curve for beginners, less industry adoption compared to TensorFlow/Keras.


<!-- page: 57 -->


## Appendix

## Recommended Reading

Deep Learning with Python by François Chollet ( 2021)

Grokking Deep Learning by Andrew W. Trask (2019)

Neural Networks and Deep Learning: A Textbook, by Charu C. Aggarwal (2023)

The Science of Deep Learning by Iddo Drori (2022)


<!-- page: 58 -->


Thank you!
