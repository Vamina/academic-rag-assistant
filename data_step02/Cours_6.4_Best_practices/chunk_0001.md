---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_6.4_Best_practices
page_end: 8
page_start: 1
source: data_step00/Cours_6.4_Best_practices.pdf
title: Cours_6.4_Best_practices
---

## Lecture: Best Practices in ML

## Guiding Principle

## Business value outweighs technical perfection.

Align the project with business needs and objectives.

Identify the key KPIs: accuracy, interpretability, inference time, etc.

Evaluate whether ML is necessary; often, simpler deterministic methods suffice.

Consider constraints: compute resources, expertise, regulations, data access delays.

## Project Priorities: A Practical Roadmap

Understand your data.

Build a robust data pipeline (data engineering).

Automate repetitive and manual tasks.

Focus on effective feature engineering.

Use ML as an exploratory tool.

Deploy models into production only after validation.

## Model Selection Strategy

Know the landscape: pros, cons, assumptions, and limitations of models.

Favor interpretability, simplicity, and maintainability over marginal accuracy gains.

Apply an iterative modeling approach:

Start with a baseline (e.g., dummy regressor/classifier).

Improve with linear models.

Progress to non-linear models as justified.

## Knowledge Management

Document code, model assumptions, objectives, limitations, and future improvements.

Facilitate collaboration and future maintenance.

Prevent redundant efforts (e.g., reinventing the wheel).

Anticipate risks of knowledge loss:

Automating tasks may reduce human expertise.

If the model fails, lack of documentation can paralyze operations.

## Model Evaluation and Monitoring

Choose metrics aligned with business KPIs (e.g., precision, recall, F1-score).

Evaluate robustness on noisy, real-world data.

Monitor models post-deployment for drift and performance decay.

Implement alerts and thresholds for retraining triggers.

## Experimentation and Reproducibility

Track experiments: model versions, hyperparameters, data splits.

Use experiment tracking tools (e.g., MLflow, Weights & Biases).

Maintain reproducibility across environments and teams.

Version control your data and configuration settings.

## Final Thoughts

ML is a tool; its success depends on context, data, and thoughtful execution.

Prioritize understanding, structure, and communication over complexity.

The best models are not just performant-they are sustainable, interpretable, and useful.
