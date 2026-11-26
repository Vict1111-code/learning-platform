# Artificial Intelligence — Source-backed progressive learning quests

> **22/22 named subjects** from [official `01-edu/Branch-AI/subjects/ai`](https://github.com/01-edu/Branch-AI/tree/master/subjects/ai) are represented locally. This is a curated pedagogical progression, **not** an official Galaxy unlock graph. The five historical adapted capstones are not current-upstream-byte-identical; all other seventeen subject instructions and audits are exact official copies, with source SHA evidence.

> **What comes before.** This track is the **project stage** of the AI path. Work the
> [AI Piscine](../00-Piscines/piscine-ai/QUESTS.md) first — it is the exercise stage, holding the byte-exact
> `01-edu/public` `subjects/ai` statements. The overlapping subject names here are the fuller
> `01-edu/Branch-AI` versions with peer audits, so the repetition is deliberate rather than duplicated work.

## Quest 01 — Python numerical and data foundations

1. [NumPy](./numpy/README.md) — arrays, shape, dtype, slicing, broadcasting, NaN, wine analysis, combinatorial optimization; 10 original exercises.
2. [Pandas](./pandas/README.md) — DataFrames, electricity consumption, e-commerce analysis and missing values; 5 exercises.
3. [Visualizations](./visualizations/README.md) — pandas charts, Matplotlib subplots, Plotly and source-provided figure references; 8 exercises.
4. [Data Wrangling with Pandas](./data-wrangling-with-pandas/README.md) — concat, merge, indexed joins, apply/agg, winsorization, unstack; 7 exercises.
5. [Time Series with Pandas](./time-series-with-pandas/README.md) — datetime index, returns, resampling, multi-asset comparisons and backtesting; 5 exercises.

## Quest 02 — Supervised machine learning fundamentals

6. [Linear Regression with Scikit-learn](./linear-regression-with-scikit-learn/README.md) — estimators, 1D regression, data splitting, diabetes progression, optional gradient descent.
7. [Classification with Scikit-learn](./classification-with-scikit-learn/README.md) — logistic regression, sigmoid, decision boundaries, train/test split, breast-cancer classification and optional multiclass.

> The official classification folder is named `classification-with-scikit-learn ` with a **trailing space**. The reconstructed local folder trims only the directory name; source text, audit, figures and official path mapping remain intact. See [NEW-OFFICIAL-SUBJECTS.json](./NEW-OFFICIAL-SUBJECTS.json).

## Quest 03 — Evaluation and production-aware modeling

8. [Train and Evaluate Machine Learning Models](./train-and-evalute-machine-learning-models/README.md) — regression/classification metrics, imbalance, algorithm comparisons and GridSearchCV. Original typo `evalute` preserved in path.
9. [Machine Learning Pipeline](./machine-learning-pipeline/README.md) — missing-value imputation, encoding, scaling and leak-free sklearn pipelines.
10. [Model Selection Methodology](./model-selection-methodology/README.md) — k-fold, cross-validation, grid search, validation and learning curves.

## Quest 04 — Statistical learning capstones

11. [Kaggle Titanic](./kaggle-titanic/README.md) — tabular survival classification and reproducible competition submission.
12. [Forest Cover Type Prediction](./forest-cover-type-prediction/README.md) — cartographic multiclass classification, EDA, model selection and final predictions.

## Quest 05 — Deep learning fundamentals

13. [Neural Networks](./neural-networks/README.md) — neuron, log loss, forward propagation and regression via NumPy.
14. [Keras](./keras/README.md) — Sequential API, dense layers, architecture and training.
15. [Keras 2](./keras-2/README.md) — optimizers, tabular regression, multiclass softmax and tuning.
16. [Emotions Detector](./emotions-detector/README.md) — CNNs, TensorBoard and facial-expression/video classification; interpret expression labels cautiously, not as verified mental states.

## Quest 06 — Language processing

17. [Natural Language Processing](./natural-language-processing/README.md) — lowercase, punctuation, tokenization, stop words, stemming and bag of words.
18. [NLP with spaCy](./natural-language-processing-with-spacy/README.md) — embeddings, sentence similarity, NER and POS tagging.
19. [NLP Scraper](./nlp-scraper/README.md) — authorized news collection, topic classification, organization extraction, sentiment and environmental-incident keyword ranking.

## Quest 07 — Financial data and interpretable decisions

20. [Backtesting on the SP500](./backtesting-on-the-sp500/README.md) — index and constituent data cleaning, monthly stock signals and backtesting.
21. [SP500 Strategies](./sp500-strategies/README.md) — time-series cross-validation, historical equity prediction and comparison of backtests.
22. [Credit Scoring](./credit-scoring/README.md) — classification discrimination, calibrated probabilities, explanatory SHAP artifacts and fairness review. **Educational demonstration only; not real lending underwriting.**

## Completion and provenance

- [x] Locate **all 22 named official AI subject directories** and original audit paths.
- [x] Restore **17 exact original statement/audit pairs** from official `01-edu/Branch-AI` (3 previous, 14 new), including all corresponding supplied assets.
- [x] Preserve the five pre-existing adapted statement/audit pairs rather than silently substituting a different edition.
- [x] Add **22 individualized** six-section learning guides.
- [x] Record separate source identities and **44 SHA-pinned original supporting assets** in [SOURCE-MANIFEST.json](./SOURCE-MANIFEST.json), [NEW-OFFICIAL-SUBJECTS.json](./NEW-OFFICIAL-SUBJECTS.json) and [PROVENANCE.md](./PROVENANCE.md).
- [x] Verify actual source-integrity CI, original files and learning guides.
- [ ] Check external URLs and source-specified remote datasets, especially the two historical missing NLP BBC CSV links.
- [ ] Independently review every original audit against reconstructed skill assumptions and confirm library/version compatibility.
- [ ] Obtain the **authoritative Galaxy node and prerequisite-edge export** before declaring this editorial sequence official. The historical planning count **27** remains distinct from 22 source-directory names.

Every main project statement or audit stays unchanged in its verified provenance tier. No student model, notebook or project implementation has been built or graded by this reconstruction.
