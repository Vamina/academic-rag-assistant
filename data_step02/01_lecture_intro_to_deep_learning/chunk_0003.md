---
auteur du cours: Lina Faik
chunk_index: 3
document_dir: data_step01\01_lecture_intro_to_deep_learning
page_end: 42
page_start: 32
source: data_step00/01_lecture_intro_to_deep_learning.pdf
title: 01_lecture_intro_to_deep_learning
---

## Hands-On Session 1/2

## Deep Learning Architectures

CNNs for Images and RNNs for Sequences

## Convolutional Neural Networks (CNNs)

Convolutional Neural Networks (CNNs) are a class of deep neural networks primarily used for processing visual data such as images.

Key components of CNNs include:

Convolutional Layers

Pooling Layers

Fully Connected Layers

Convolutional layers are a fundamental building block of CNNs:

Pooling layers are another essential component of CNNs:

| 2 | 2 | 7 | 3 |
|-----|-----|-----|-----|
| 9 | 4 | 6 | 1 |
| 8 | 5 | 2 | 4 |
| 3 | 1 | 2 | 6 |

Fully connected layers, also known as dense layers, are a type of layer commonly used in neural networks, including convolutional neural networks (CNNs).

CNNs have achieved remarkable success in various computer vision tasks, including image classification, object detection, and image segmentation.

Here are some famous CNN-architectures:

-LeNet-5: One of the earliest and most widely known CNN architectures introduced in 1998 and is primarily used for handwritten and machine-printed character recognition.

-AlexNet: AlexNet competed in the ImageNet Large Scale Visual Recognition Challenge in 2012.

-VGG (VGG16 and VGG19): VGG stands for Visual Geometry Group. It is a standard deep Convolutional Neural Network (CNN) architecture with multiple layers. VGG16 and VGG19 consist of 16 and 19 convolutional layers respectively (2014)

-GoogLeNet (Inception v1): Proposed by researchers at Google, it won the ImageNet Large Scale Visual Recognition Challenge in 2014. It introduced the concept of 'Inception Modules' that allow the network to choose between multiple convolutional filter sizes in each block.

-ResNet (Residual Network) : Proposed by researchers at Microsoft Research in 2015, it introduced the concept of 'Residual Blocks' that include shortcut skip connections to jump over some layers. This allows the training of much deeper neural networks without the problems caused by vanishing/exploding gradients.

Example: VGG-16

## Recurrent Neural Networks (RNNs)

Recurrent Neural Networks (RNNs) are a type of neural network architecture designed to effectively model sequential data by maintaining a form of memory.

Unlike feedforward neural networks, where information flows in one direction from input to output, RNNs have connections that loop back on themselves, allowing them to exhibit temporal dynamics and capture dependencies across time steps.

RNNs are well-suited for tasks involving sequential data:

They can process input sequences of variable length

They can capture long-range dependencies between elements in the sequence.

## Feed-Forward Neural Network
