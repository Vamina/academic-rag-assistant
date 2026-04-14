---
auteur du cours: Lina Faik
chunk_index: 2
document_dir: data_step01\02_lecture_nlp
page_end: 54
page_start: 31
source: data_step00/02_lecture_nlp.pdf
title: 02_lecture_nlp
---

## Bag-of-Words

## Term Frequency-Inverse Document Frequency(TF-IDF)

## Classification metrics 02. NLP Techniques Using Machine Learning

## Confusion matrix

| Hours of Study | Hours of Sleep | Exam results | Model Prediction |
|------------------|------------------|----------------|--------------------|
| High | Medium | Success | Success |
| Low | Medium | Success | Fail |
| High | | | |
| | Low | Success | Fail |
| High | Low | Fail | Fail |
| Very High | Low | Fail | Success |

| | Prediction Success | Prediction Fail |
|----------------|----------------------|-------------------|
| Actual Success | TP | FN |
| Actual Fail | FP | TN |

| Hours of Study | Hours of Sleep | Exam results | Model Prediction | | Prediction Success | Prediction Fail |
|------------------|------------------|----------------|--------------------|----------------|----------------------|-------------------|
| High | Medium | Success | Success | | | |
| Low | Medium | Success | Fail | Actual Success | TP = 1 | FN |
| High | Low | Success | Fail | | | |
| High | Low | Fail | Fail | Actual Fail | FP | TN |
| Very High | Low | Fail | Success | | | |

Confusion matrix

| High | Low | Success | Fail |

|------------------|------------------|----------------|--------------------|----------------|----------------------|-------------------|
| Low | Medium | Success | Fail | Actual Success | TP = 1 | FN = 2 |
| High | Low | Fail | Fail | Actual Fail | FP = 1 | TN = 1 |

| Actual Success | TP = 1 | FN = 2 |
| Actual Fail | FP = 1 | TN = 1 |

## Accuracy:

What is the error rate?

## Precision:

What percentage of actual success is achieved among the predicted successes?

| Prediction Success | Prediction Fail |
|----------------------|-------------------|
| TP = 1 | FN = 2 |
| FP = 1 | TN = 1 |

Recall:

What percentage of predicted success corresponds to the actual successes?

F-Score:

Harmonic mean of precision and recall

ROC Curve

Advanced NLP with Deep Learning

## 04. Advanced NLP with Deep Learning

## What makes deep learning significant in NLP lately?

Capability to learn complex patterns

## ✓ Particularly suited to NLP

-Embedding-driven representation learning

-Proficiency in handling sequential data

## ✓ Scalability and Generalization:

-Large datasets, complex tasks

-Simplified preprocessing with limited manual feature engineering or preprocessing

-Enabling multi-modal NLP

State-of-the-Art Performance

Availability of Pretrained Models

Continual Innovation and Research

## Word embeddings 04. Advanced NLP with Deep Learning

-Dense vector representations of words in a continuous vector space

-Learned from large text corpora using techniques such as Word2Vec, GloVe, or FastText.

-They capture semantic relationships between words, enabling algorithms to understand and process natural language more effectively.
