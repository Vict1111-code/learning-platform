# AI Branch — Evidence-tiered prerequisite matrix

This describes **recommended technical preparation**, not source-certified Galaxy unlock edges.

| Current project | Suggested preparation | Core deliverable |
| --- | --- | --- |
| [NumPy](./numpy/README.md) | Python, types and array fundamentals | Ten array/vectorization/data exercises |
| [Pandas](./pandas/README.md) | NumPy arrays, CSV loading, summary statistics | Five DataFrame/cleaning exercises |
| [Data wrangling](./data-wrangling-with-pandas/README.md) | Pandas indexing, joins, groupby, reshaping | Seven data manipulation exercises |
| [Kaggle Titanic](./kaggle-titanic/README.md) | Python + pandas, train/validation splits, preprocessing and baseline supervised classification | Reproducible Kaggle submission and learning journal |
| [NLP Scraper](./nlp-scraper/README.md) | Python, website access rules, structured data, supervised text classification, spaCy | 300+ authorized news articles, ORG NER, topics, sentiment and ranking |
| [Emotions Detector](./emotions-detector/README.md) | NumPy images, CNNs, Keras/TensorFlow, OpenCV, model generalization | CNN, TensorBoard, 48×48 crops and video predictions |
| [Credit Scoring](./credit-scoring/README.md) | Classification and ROC-AUC, imbalance, calibrated probabilities, SHAP | Probability-of-default scoring pipeline and three individual explanations |
| [SP500 Strategies](./sp500-strategies/README.md) | Time series, multi-index pandas, leakage-free validation, backtesting | Chronological model selection, out-of-fold signals and honest PnL/drawdown report |

## Important assessment boundaries

- **Kaggle Titanic** provides a practical foundation for the more demanding ML projects; no current original statement proves that passing it is an official Galaxy prerequisite.
- **NLP Scraper** requires a labeled BBC topic data pair; verify local/archive availability before calling its test reproduction complete. Respect robots/site policies and avoid unverified corporate scandal allegations.
- **Emotions Detector** has a required from-scratch CNN and mandatory TensorBoard; pretrained CNN use is an optional enhancement. Facial expression does not reliably determine subjective inner emotion.
- **Credit Scoring** requires global and local explanations and source-specified score thresholds; ROC-AUC alone does not calibrate probabilities. Avoid deploying course data/model in real lending decisions.
- **SP500 Strategies** requires temporal cross-validation and correct D+1/D+2 return alignment; even a strong historical backtest does not prove future profitability.
- The official [Branch-AI source tree](https://github.com/01-edu/Branch-AI/tree/master/subjects/ai) contains **14 further named directories** not yet represented as top-level projects here; these are evidence for further reconstruction, not proof of a single official sequential order.

See [PROVENANCE.md](./PROVENANCE.md) for source-version differences.
