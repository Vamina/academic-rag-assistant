<!-- source_pdf: data_step00/Cours_6.4_Best_practices.pdf -->

<!-- page: 1 -->


## Lecture: Best Practices in ML

Alexis BOGROFF SDA June 7, 2025


<!-- page: 2 -->


## Guiding Principle

## Business value outweighs technical perfection.

Align the project with business needs and objectives.

Identify the key KPIs: accuracy, interpretability, inference time, etc.

Evaluate whether ML is necessary; often, simpler deterministic methods suffice.

Consider constraints: compute resources, expertise, regulations, data access delays.


<!-- page: 3 -->


## Project Priorities: A Practical Roadmap

Understand your data.

Build a robust data pipeline (data engineering).

Automate repetitive and manual tasks.

Focus on effective feature engineering.

Use ML as an exploratory tool.

Deploy models into production only after validation.


<!-- page: 4 -->


## Model Selection Strategy

Know the landscape: pros, cons, assumptions, and limitations of models.

Favor interpretability, simplicity, and maintainability over marginal accuracy gains.

Apply an iterative modeling approach:

Start with a baseline (e.g., dummy regressor/classifier).

Improve with linear models.

Progress to non-linear models as justified.


<!-- page: 5 -->


## Knowledge Management

Document code, model assumptions, objectives, limitations, and future improvements.

Facilitate collaboration and future maintenance.

Prevent redundant efforts (e.g., reinventing the wheel).

Anticipate risks of knowledge loss:

Automating tasks may reduce human expertise.

If the model fails, lack of documentation can paralyze operations.


<!-- page: 6 -->


## Model Evaluation and Monitoring

Choose metrics aligned with business KPIs (e.g., precision, recall, F1-score).

Evaluate robustness on noisy, real-world data.

Monitor models post-deployment for drift and performance decay.

Implement alerts and thresholds for retraining triggers.


<!-- page: 7 -->


## Experimentation and Reproducibility

Track experiments: model versions, hyperparameters, data splits.

Use experiment tracking tools (e.g., MLflow, Weights & Biases).

Maintain reproducibility across environments and teams.

Version control your data and configuration settings.


<!-- page: 8 -->


## Final Thoughts

ML is a tool; its success depends on context, data, and thoughtful execution.

Prioritize understanding, structure, and communication over complexity.

The best models are not just performant-they are sustainable, interpretable, and useful.
