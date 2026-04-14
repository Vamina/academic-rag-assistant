---
auteur du cours: Lina Faik
chunk_index: 4
document_dir: data_step01\02_lecture_nlp
page_end: 67
page_start: 61
source: data_step00/02_lecture_nlp.pdf
title: 02_lecture_nlp
---

## 4. Minkowski Distance :

Generalization of both Euclidean distance (when p=2) and Manhattan distance (when p=1).

## Word embeddings - GloVe

-Global Vectors for Word Representation

-Introduced in 2014 by Stanford researchers.

-Developed as an improvement over previous word embedding techniques by leveraging global word-word co-occurrence statistics to capture semantic relationships between words

## Co-occurrence Matrix:

-GloVe learns word embeddings by leveraging global word-word co-occurrence statistics from a large corpus.

-It constructs a global word-word co-occurrence matrix where each entry represents the frequency of co-occurrence of two words within a context window.

-I like studying ML.

-I like NLP.

-I enjoy learning.

| | I | like | enjoy | studying | ML | NLP | learning |
|----------|-----|--------|---------|------------|------|-------|------------|
| I | 0 | | | | | | |
| like | 2 | 0 | | | | | |
| enjoy | 1 | 0 | 0 | | | | |
| studying | 0 | 1 | 0 | 0 | | | |
| ML | 0 | 0 | 0 | 1 | 0 | | |
| NLP | 0 | 1 | 0 | 0 | 0 | 0 | |
| learning | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

## Objective Function:

It aims to learn word embeddings such that the dot product of these embeddings reflects the logarithm of the probability of word co-occurrences.

## Training Process:

Uses gradient descent to minimize the difference between predicted and actual co-occurrence probabilities.

Adjusts word embeddings iteratively based on global and local context information.

## Output Embeddings:

Each word is represented by a dense vector in an embedding space.

Words with similar meanings or contexts are closer together in this space.

## Efficiency:

Efficiently captures global word statistics and learns embeddings that encode semantic relationships in large text datasets.

-Pre-trained GloVe embeddings trained on large text corpora, such as Wikipedia or Common Crawl, are available for download and can be readily used in downstream NLP tasks.

-They may not capture local context information as effectively as models like Word2Vec, which consider local word co-occurrences within a small context window.

## Word embeddings - FastText

-Introduced by Facebook AI Research in 2016.

-It was developed to address the limitations of traditional word embedding techniques in handling out-of-vocabulary words and capturing morphological information in languages with rich morphology.

-It extends the Word2Vec model by considering subword information, such as character n-grams, in addition to whole words.

Subword Information:

-It considers subword information (character n-grams) alongside whole words. It enables it to handle out-of-vocabulary words and morphologically rich languages better.

Handling Out-of-Vocabulary Words:

-It can generate embeddings for out-of-vocabulary words by averaging the embeddings of its character n-grams.

Better Representation for Rare Words:

-By incorporating subword embeddings, FastText can represent rare words or words with limited occurrences more effectively compared to Word2Vec or GloVe.

Flexibility in Vector Composition

-It offers flexibility in the choice of n-gram size and the ability to fine-tune embeddings for specific tasks.

Enhanced Semantic Representations
