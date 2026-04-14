---
auteur du cours: Lina Faik
chunk_index: 3
document_dir: data_step01\02_lecture_nlp
page_end: 62
page_start: 54
source: data_step00/02_lecture_nlp.pdf
title: 02_lecture_nlp
---

## Word embeddings 04. Advanced NLP with Deep Learning

-Dense vector representations of words in a continuous vector space

-Learned from large text corpora using techniques such as Word2Vec, GloVe, or FastText.

-They capture semantic relationships between words, enabling algorithms to understand and process natural language more effectively.

## Word embeddings - Word2Vec

-Popular word representation technique used in NLP to learn dense vector representations of words.

-Introduced in 2013 by a team of researchers at Google led by Tomas Mikolov.

-Captures semantic similarity between words, meaning that similar words are represented by similar vectors in the embedding space.

-This property allows Word2Vec embeddings to capture relationships between words such as synonyms, analogies, and word associations.

Word2Vec employs a shallow neural network with either a Continuous Bag-of-Words (CBOW) or Skip-gram architecture.

-CBOW predicts a target word based on its context words

-Skip-gram predicts context words given a target word.

During training, Word2Vec learns word embeddings by optimizing the neural network to predict the context words (or target word) given the input words (or context word).

The embeddings are adjusted iteratively through backpropagation to minimize the prediction error.

## ✅ Advantages

-Computationally efficient and scalable

-Suitable for training on large text corpora.

-Word2Vec can handle millions of words and produce high-quality embeddings even with limited computational resources.

## ❌ Limitations:

-Word2Vec may not capture rare or out-of-vocabulary words effectively, as it relies on the frequency of words in the training data.

-It may also struggle with capturing complex semantic relationships and word senses.

## Similarity Metrics for Vectors

## 1. Cosine Similarity:

Measures the cosine of the angle between two vectors.

## Formula:

Range: [-1, 1], where 1 indicates identical directions, -1 indicates opposite directions, and 0 indicates orthogonality.

## Euclidean Distance :

Measures the straight-line distance between two vectors in Euclidean space.

Range: [0, ∞), with 0 indicating identical vectors.

## 3. Manhattan Distance (L1 distance):

Measures the sum of the absolute differences between corresponding coordinates of two vectors.

Range: [0, ∞).

## 4. Minkowski Distance :

Generalization of both Euclidean distance (when p=2) and Manhattan distance (when p=1).

## Word embeddings - GloVe

-Global Vectors for Word Representation

-Introduced in 2014 by Stanford researchers.

-Developed as an improvement over previous word embedding techniques by leveraging global word-word co-occurrence statistics to capture semantic relationships between words
