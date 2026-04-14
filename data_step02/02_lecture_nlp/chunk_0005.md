---
auteur du cours: Lina Faik
chunk_index: 5
document_dir: data_step01\02_lecture_nlp
page_end: 82
page_start: 68
source: data_step00/02_lecture_nlp.pdf
title: 02_lecture_nlp
---

## Recurrent Neural Networks (RNNs)

Recurrent Neural Networks (RNNs) are a type of neural network architecture designed to effectively model sequential data by maintaining a form of memory.

Unlike feedforward neural networks, where information flows in one direction from input to output, RNNs have connections that loop back on themselves, allowing them to exhibit temporal dynamics and capture dependencies across time steps.

RNNs are well-suited for tasks involving sequential data:

They can process input sequences of variable length

They can capture long-range dependencies between elements in the sequence.

## Feed-Forward Neural Network

## Recurrent Neural Network

onetoone e.g. image

classification onetomany

e.g. image captioning

manytoone e.g. sentiment

analysis

e.g. machine translation

manytomany e.g. video

classification

## ❌ Limitations of traditional RNNs:

-RNNs can suffer from vanishing and exploding gradients, where the gradient becomes either extremely small (vanishing) or excessively large (exploding), impacting the network's ability to learn effectively.

-Due to the sequential nature of RNNs, training can be time-consuming.

-RNNs exhibit short-term memory, causing them to forget information as training progresses, particularly over longer periods.

LSTM and GRU architectures address these issues:

LSTM and GRU architectures address the vanishing gradient problem by incorporating specialized gating mechanisms that regulate the flow of information through the network.

✓ These gates allow the models to selectively remember or forget information over long sequences, mitigating the issue of short-term memory and enabling the capture of long-term dependencies more effectively.

Bidirectional LSTM

## Recommended reading

Speech and Language Processing, by Daniel Jurafsky and James H. Martin (2019)

Deep Learning for Natural Language Processing, by Palash Goyal, Sumit Pandey, and Karan Jain (2018)

Natural Language Processing in Action, by Lane, Howard, and Hapke (2019)

Python Natural Language Processing, by Jalaj Thanaki (2019)
