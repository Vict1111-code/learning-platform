## Credit scoring

### Overview

The goal of this project is to implement a scoring model based on various source of data ([check data documentation](./readme_data.md)) that returns the probability of default. In a nutshell, credit scoring represents an evaluation of how well the bank's customer can pay and is willing to pay off debt. It is also required that you provide an explanation of the score. For example, your model returns that the probability that one client doesn't pay back the loan is very high (90%). The reason behind is that variable_xxx which represents the ability to pay back the past loan is low. The output interpretability will appear in a visualization.

### Role play

Hey there, future credit scoring expert! Ready to dive into the exciting world of predicting loan defaults? You're in for a treat! This project is all about building a nifty model that can help figure out how likely someone is to pay back their loan. Cool, right?

### Learning Objective

The ability to understand the underlying factors of credit scoring is important. Credit scoring is subject to more and more regulation, so transparency is key. And more generally, more and more companies prefer transparency to black box models.

Historical timeline of machine learning techniques applied to credit scoring

- [Machine Learning or Econometrics for Credit Scoring: Let’s Get the Best of Both Worlds](https://hal.archives-ouvertes.fr/hal-02507499v3/document)

### Instructions

#### Scoring model

There are 3 expected deliverables associated with the scoring model:

- An exploratory data analysis notebook that describes the insights you find out in the data set.
- The trained machine learning model with the features engineering pipeline:
  - Do not forget: **Coming up with features is difficult, time-consuming, requires expert knowledge. ‘Applied machine learning’ is basically feature engineering.**
  - The model is validated if the **AUC on the test set is at minimum 55%, ideally to 62% included (or in best cases higher than 62% if you can !)**.
  - The labelled test data is not publicly available. However, a Kaggle competition uses the same data. The procedure to evaluate test set submission is the same as the one used for the project 1.
  - Here are the [DataSets](https://assets.01-edu.org/ai-branch/project5/home-credit-default-risk.zip).

- A report on model training and evaluation:
  - Include learning curves (training and validation scores vs. training set size or epochs) to demonstrate that the model is not overfitting.
  - Explain the measures taken to prevent overfitting, such as early stopping or regularization techniques.
  - Justify your choice of when to stop training based on the learning curves.

#### Kaggle submission

The way the Kaggle platform works is explained in the challenge overview page. If you need more details, I suggest [this resource](https://www.kaggle.com/datasets/parisrohan/credit-score-classification) that gives detailed explanations.

- Create a username following that structure: username*01EDU* location_MM_YYYY. Submit the description profile and push it on the Git platform the first day of the week. Do not touch this file anymore.

- A text document `model_report.txt` that describes the methodology used to train the machine learning model :
  - Algorithm
  - Why the accuracy shouldn't be used in that case?
  - Limit and possible improvements

#### Model interpretability

This part hasn't been covered during the piscine. Take the time to understand this key concept.
There are different level of transparency:

- **Global**: understand important variables in a model. This answers the question: "What are the key variables to the model ? ". In that case it will tell if the revenue is more important than the age to the model for example. This allows to check that the model relies on important variables. No one wants his credit to be refused because of the weather in Lisbon !
- **Local**: each observation gets its own set of interpretability factors. This greatly increases its transparency. We can explain why a case receives its prediction and the contributions of the predictors. Traditional variable importance algorithms only show the results across the entire population but not on each individual case. The local interpretability enables us to pinpoint and contrast the impacts of the factors.

There are 2 tools you can use to analyse your model and its predictions: - Features importance (available if you use a Scikit Learn model) - [SHAP library](https://shap.readthedocs.io/en/latest/)

Implement a program that takes as input the trained model, the customer id ... and returns:

- the score and the SHAP force plot associated with it
- Plotly visualization that show:
  - key variables describing the client and its loan(s)
  - comparison between this client and other clients

Choose the 3 clients of your choice, compute the score, run the visualizations on their data and save them.

- Take 2 clients from the train set:
  - 1 on which the model is correct and the other on which the model is wrong. Try to understand why the model got wrong on this client.
- Take 1 client from the test set

#### Bonus

Implement a dashboard (using [Dash](https://dash.plotly.com/)) that takes as input the customer id and that returns the score and the required visualizations.

### Project repository structure:

```
project
│   README.md
│   requirements.txt
│
└───data
│   │   ...
│
└───results
│   │
|   |───model (free format)
│   │   │   my_own_model.pkl
│   │   │   model_report.txt
│   │
|   |feature_engineering
│   │   │   EDA.ipynb
│   │
|   |───clients_outputs
|   |   |   client1_correct_train.pdf  (free format)
│   │   │   client2_wrong_train.pdf  (free format)
│   │   │   client_test.pdf   (free format)
│   │
|   |───dashboard (optional)
|   |   |   dashboard.py  (free format)
│   │   │   ...
|
|───scripts (free format)
│   │   train.py
│   │   predict.py
│   │   preprocess.py
```

- `README.md` introduces the project, how to run the code, and shows the username.
- `requirements.txt` contains all libraries required to run the code.
- `username.txt` contains the username, the last modified date of the file **has to correspond to the first day of the project**.
- `EDA.ipynb` contains the exploratory data analysis. This file should contain all steps of data analysis that contributed or not to improve the score of the model. It has to be commented so that the reviewer can understand the analysis and run it without any problem.

- `scripts` contains python file(s) that perform(s) the feature engineering, the model's training and prediction on the test set. It could also be one single Jupyter Notebook. It has to be commented to help the reviewers understand the approach and run the code without any bugs.

### Tips

Remember, creating a great credit scoring model is like baking a perfect cake - it takes the right ingredients, careful preparation, and a dash of creativity. You've got this!

### Resources

- [Interpreting machine learning models](https://neptune.ai/blog/ml-model-interpretation-tools)

---

## Reconstruction learning guide

> This is a separate educational supplement. The *pre-existing local statement* above and its audit are byte-preserved. The original upstream `01-edu/Branch-AI` versions differ; see [track provenance](../PROVENANCE.md). This guide does not replace an official evaluator or prove model performance.

### Prerequisites

Python, pandas, NumPy, supervised classification, stratified train/validation splits, class imbalance, ROC-AUC, and model calibration. Complete an introductory [Titanic classification exercise](../kaggle-titanic/README.md) first as **recommended preparation**, not a documented official unlock.

### Skills, Tech Stack & Concepts

- **Task:** Predict probability of loan default, not simply a yes/no label; target discrimination **test AUC at least 0.55**, with the original statement's 0.62 benchmark treated as an aspirational target.
- **Stack:** Python, pandas/scikit-learn, appropriate classification estimators, preprocessing and feature engineering pipelines, SHAP explanations and Plotly visualizations.
- **Artifacts:** Reproducible EDA notebook, trained pipeline/model and `model_report.txt`, training/validation learning curves, prediction routine, and three client-specific reports, including one correct and one incorrect training prediction plus one test client.
- **Interpretability:** Distinguish global feature importances from local client-level contributions. Explain uncertainty and validate explanations against the model's actual preprocessing.

### Suggested implementation milestones

1. Read the source data dictionary and inspect schemas, outcome distribution, missing values, joins and data leakage risks; separate train/validation sets before fitting preprocessors.
2. Build a simple documented baseline, then a leakage-safe feature-engineering/classification pipeline; evaluate ROC-AUC and class balance effects.
3. Tune on validation folds and assess generalization with learning curves. Keep final held-out evaluation separated from feature/threshold tuning.
4. Save a reproducible model, report training methodology, AUC, why plain accuracy is misleading, overfitting controls and limitations.
5. Produce global feature-importance analysis plus SHAP and Plotly explanations for three selected clients; retain saved outputs and link each to a specific model revision.
6. Compare the full deliverable tree with the [original peer audit](./audit/README.md), identifying mandatory versus optional Dash dashboard features.

### Independent test matrix

- [ ] EDA covers leakage, missingness, class imbalance and meaningful features.
- [ ] AUC evaluation uses held-out labels correctly; model files and prediction pipeline reload reproducibly.
- [ ] Saved learning curves and `model_report.txt` explain performance and stopping decisions.
- [ ] Three client reports include actual probabilities, local SHAP explanation and comparisons.
- [ ] The source-required username/file-date and required artifact structure are present.
- [ ] Optional interactive dashboard is not confused with mandatory interpretability outputs.

### Source and dependency caveats

The current reconstructed source/audit differ from today's official `01-edu/Branch-AI` versions; see [track provenance](../PROVENANCE.md). The phrase “probability of default” requires calibration checks beyond ROC-AUC if a prediction is to be interpreted as a numerical risk probability. Real credit scoring can affect people's access to finance: use consented public data and discuss fairness, privacy, proxy discrimination and explainability. **Do not use this classroom model for lending decisions.**

### Learning Resources

- [Scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [Scikit-learn common pitfalls and data leakage](https://scikit-learn.org/stable/common_pitfalls.html)
- [SHAP documentation](https://shap.readthedocs.io/en/latest/)
- [Original local audit](./audit/README.md)

---

**Navigation:** [↑ Artificial Intelligence projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
