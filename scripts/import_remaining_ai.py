#!/usr/bin/env python3
"""Restore 14 official Branch-AI source trees and append individualized study guides.

Run only on a clean isolated GitHub Actions runner with a verified shallow clone
of official 01-edu/Branch-AI. Copy bytes, not generated/rewritten sources.
Never execute anything from upstream. Byte integrity uses Git blob SHA-1.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

SOURCE_NAMES = [
    "backtesting-on-the-sp500",
    "classification-with-scikit-learn ",
    "forest-cover-type-prediction",
    "keras-2",
    "keras",
    "linear-regression-with-scikit-learn",
    "machine-learning-pipeline",
    "model-selection-methodology",
    "natural-language-processing-with-spacy",
    "natural-language-processing",
    "neural-networks",
    "time-series-with-pandas",
    "train-and-evalute-machine-learning-models",
    "visualizations",
]
TARGET_NAMES = {n: n.rstrip() for n in SOURCE_NAMES}
BOUNDARY = b"\n---\n\n## Reconstruction learning guide\n\n"
HEADINGS = ("Prerequisites", "Skills, Tech Stack & Concepts",
            "Suggested implementation milestones", "Independent test matrix",
            "Source and dependency caveats", "Learning Resources")

GUIDES = {
"visualizations": (
"NumPy and pandas DataFrame fundamentals, Jupyter notebooks, simple descriptive statistics.",
"Python, pandas plotting, Matplotlib and Plotly; eight source exercises (environment plus seven plots). Distinguish distribution, line, subplot and boxplot semantics.",
"Set up environment; inspect source plot references; implement pandas Series/DataFrame charts; construct Matplotlib figures and subplots; create Plotly interactive and box plots; compare titles, axes, data and layout to the canonical audit.",
"Verify all seven expected plot designs and environment check, accurate labels/scales, source-driven input values, and saved reproducible notebook outputs.",
"Seven source PNGs are canonical visual references; plot appearance varies across library versions. Never regenerate or modify the original screenshots.",
"https://matplotlib.org/stable/tutorials/index.html;https://plotly.com/python/;https://pandas.pydata.org/docs/user_guide/visualization.html"),
"linear-regression-with-scikit-learn": (
"NumPy, pandas, scatter plotting, linear functions and train/test methodology.",
"Python scikit-learn estimators, one-dimensional linear regression, holdout splits, diabetes-progression dataset and optional gradient descent; five main plus optional exercise.",
"Inspect source examples; fit a reproducible 1D estimator; plot predictions/residuals; partition train/test; forecast diabetes progression; assess the optional gradient-descent algorithm only after core tests.",
"Match original audit numeric outputs and chart interpretation, avoid fitting on test rows, distinguish in-sample versus held-out scores and mark gradient descent optional.",
"Original includes ~18.8 MB animated GIF and several PNGs; preserve as data without execution. Scikit-learn 0.22 APIs may differ from current releases.",
"https://scikit-learn.org/stable/modules/linear_model.html;https://scikit-learn.org/stable/modules/cross_validation.html"),
"classification-with-scikit-learn": (
"Linear regression and basic NumPy/matplotlib; binary labels, sigmoid and probabilities.",
"Logistic regression, sigmoid, decision boundaries in 1D/2D, train/test split, breast-cancer prediction, optional multiclass classification.",
"Implement the prescribed estimator; calculate and plot sigmoid; visualize decision boundaries; split train/test correctly; evaluate breast-cancer classifier; document optional multiclass result separately.",
"Verify class predictions and probability ranges, boundary orientation, held-out metrics and source image outputs across exercises 0–5; distinguish optional multiclass task.",
"The official folder name has a trailing space; local directory is normalized to classification-with-scikit-learn while official source mapping is pinned. Historical source gender/height example is explanatory, not a fair-decision dataset.",
"https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression;https://scikit-learn.org/stable/modules/model_evaluation.html"),
"train-and-evalute-machine-learning-models": (
"Regression, binary classification, model evaluation and train/test splitting.",
"Python, scikit-learn, MSE/MAE/R2, accuracy/precision/recall/F1/AUC, confusion matrices, regression/classification estimators and GridSearchCV.",
"Implement metric formulas and library equivalents; test on class-imbalanced examples; fit regression and classification pipelines; compare candidate estimators; tune grid search within training folds; summarize chosen metrics.",
"Check source expected metric values, evaluation on held-out labels, distinct regression/classification outputs, confusion-matrix order and no tuning on the final test set.",
"The original directory spells 'evalute', retain it. Original text may imply using a test set for model selection; teach train/cross-validation selection and reserve final test for unbiased evaluation.",
"https://scikit-learn.org/stable/modules/model_evaluation.html;https://scikit-learn.org/stable/modules/grid_search.html"),
"machine-learning-pipeline": (
"Pandas categorical data and missing values; sklearn estimators and fit/transform.",
"Python sklearn Pipeline and ColumnTransformer, imputers, scalers, OneHotEncoder, OrdinalEncoder, and model evaluation.",
"Inspect mixed-type data; implement per-column missing-value handling; compare scaling; encode categorical variables; combine transformations in a pipeline; fit the full pipeline on training data only.",
"Validate encoded column shape, unseen category handling, null-value treatment, and leakage-free cross-validation; compare original peer-audit data examples.",
"One-hot encoding can explode dimensionality; do not fit imputers/encoders to held-out test data. Original version-specific sklearn API names may differ.",
"https://scikit-learn.org/stable/modules/compose.html;https://scikit-learn.org/stable/common_pitfalls.html"),
"model-selection-methodology": (
"Sklearn pipelines, train/test split, classification metrics and parameter search.",
"K-fold cross-validation, cross_val_score, GridSearchCV, validation curves, learning curves, bias/variance diagnosis.",
"Draw/inspect folds; build leak-free cross-validation pipeline; run GridSearchCV on training folds; plot validation and learning curves; compare hyperparameters and error intervals.",
"Confirm fold disjointness, no test-data tuning, consistent random seeds, correct scoring metric, and curves against original audit and two supplied PNGs.",
"A single holdout score is noisy; reserve the untouched test partition. Original text contains potentially confusing 'best test score' wording; clarify in guide without editing source.",
"https://scikit-learn.org/stable/modules/cross_validation.html;https://scikit-learn.org/stable/modules/learning_curve.html"),
"forest-cover-type-prediction": (
"Supervised multiclass classification, feature engineering, validation and pipelines.",
"Cartographic forest cover categories, EDA, data preparation, model selection, saved best_model.pkl, predict.py and test_predictions.csv.",
"Read source data dictionary; perform EDA; derive hydrology/geography features; build class-balanced validation; compare models; freeze pipeline; generate held-out submission file.",
"Check expected file tree, data schema, reproducible model selection, absence of test-label leakage, output prediction ID ordering and full audit deliverables.",
"The original says test.csv is withheld until the last day; do not fabricate test labels or test-set metrics. Inspect whether source provides the dataset in its tree or only references files.",
"https://scikit-learn.org/stable/supervised_learning.html;https://scikit-learn.org/stable/modules/compose.html"),
"neural-networks": (
"NumPy matrix multiplication, logistic regression, gradients and basic loss functions.",
"Neuron activation, multilayer neural networks, log loss, forward propagation and regression modeled with NumPy.",
"Set up environment; implement single neuron; combine layers; evaluate binary log loss; calculate vectorized forward pass; implement final regression-oriented network.",
"Verify tensor dimensions, activations/loss numerics against canonical audit, deterministic seeds and expected shapes without importing pretrained outputs.",
"Manual implementations precede Keras; do not confuse training-loss minimization with generalization. Original source image diagrams are preserved.",
"https://numpy.org/doc/stable/;https://www.deeplearningbook.org/"),
"keras": (
"Neural Networks fundamentals, Python and NumPy arrays.",
"Keras/TensorFlow Sequential API, Dense layers, model architecture, compile/fit and optimization experiments.",
"Create environment; build Sequential models; add Dense layers and activations; inspect layer shapes and parameters; vary architecture and optimizer; compare audit outputs.",
"Verify model summary, layer dimensions, loss/metric definitions, training history and ability to reproduce trends despite stochastic initialization.",
"The original was authored for older Keras/TensorFlow versions; seed and library changes can affect numerical results. Do not claim model accuracy not measured.",
"https://keras.io/guides/sequential_model/;https://keras.io/guides/training_with_built_in_methods/"),
"keras-2": (
"Complete Keras basics and understand regression/classification losses.",
"Keras optimizers, tabular regression with original auto-mpg.csv, multiclass softmax and multiclass architecture tuning.",
"Inspect auto-MPG data; normalize features with train-only statistics; compare regression optimizers; train tabular regression; implement multiclass softmax and tune multiclass models.",
"Confirm validation curves, softmax probabilities summing to one, appropriate regression losses, no test leakage and all source-required exercise outputs.",
"Model runs are stochastic; compare meaningful invariants rather than demanding byte-identical floating-point training trajectories. Preserve original auto-mpg.csv.",
"https://keras.io/api/optimizers/;https://keras.io/api/losses/"),
"natural-language-processing": (
"Python string operations and list comprehensions, basic text statistics.",
"NLP text cleaning: lowercase, punctuation, tokenization, stop words, stemming, preprocessing and bag-of-words vectorization via NLTK/sklearn.",
"Normalize text case; remove specified punctuation; tokenize; filter stop words; stem terms; compose deterministic preprocessing; build bag-of-words representation.",
"Validate sample token sequences and count matrix shape/vocabulary against the original audit; document language and stemming choices.",
"Stop-word removal and stemming lose information; do not assume all languages or downstream tasks require identical preprocessing.",
"https://www.nltk.org/;https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction"),
"natural-language-processing-with-spacy": (
"Complete NLP preprocessing and vectorization, basic Python text processing.",
"spaCy pretrained embeddings, tokenizer, semantic/sentence similarity, named entity recognition (NER) and part-of-speech tagging.",
"Install compatible spaCy model; inspect embedding vectors; tokenize sentences; calculate vector similarity; compare sentence similarity; extract entities and POS tags.",
"Verify token boundaries, embedding dimensions, similarity rankings and NER/POS labels from original audit and included example plot.",
"Pretrained spaCy model availability and similarity outcomes change across versions. Named entities/embedding similarity are approximate, not proof of truth.",
"https://spacy.io/usage/spacy-101;https://spacy.io/usage/linguistic-features"),
"time-series-with-pandas": (
"Pandas datetime indexes, resampling, vectorized calculations and basic finance terms.",
"Datetime Series, return series, multi-asset returns, rolling/resampling, simple vectorized financial backtest.",
"Parse and align date indices; compute regular frequency and returns; construct multi-asset table; calculate lagged positions; backtest without look-ahead bias.",
"Validate dates, group boundaries, sign/direction conventions, strategy return alignment, period totals and original audit sample outputs.",
"Backtest profitability does not imply real-world performance; trading costs and look-ahead/survivorship bias must be noted.",
"https://pandas.pydata.org/docs/user_guide/timeseries.html;https://pandas.pydata.org/docs/user_guide/window.html"),
"backtesting-on-the-sp500": (
"Complete pandas time series and source-aware ML feature/signal design.",
"S&P 500 and stock_prices.csv preprocessing, outlier/missing price audits, monthly stock signals, top-20 selection and reproducible portfolio backtest.",
"Read stock and index data; inspect bad/missing adjusted prices; produce leakage-free monthly signal; select 20 equities on eligible dates; simulate equal-dollar allocation; plot comparison with index.",
"Check original data files and expected schema, day/month boundaries, nonnegative holdings, signal date versus realized next-month price and original audit plots/outputs.",
"Original source explicitly warns its historical stock dataset has errors, missingness and splits; resulting backtests can be abnormal. Keep data caveats and do not claim trading reliability.",
"https://pandas.pydata.org/docs/user_guide/timeseries.html;https://www.investopedia.com/terms/b/backtesting.asp"),
}

def sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def guide(name: str) -> bytes:
    sections = GUIDES[name]
    if len(sections) != 6:
        raise ValueError(f"{name}: six guide components required")
    labels = HEADINGS
    text = ("> Editorial study supplement only: original official `01-edu/Branch-AI`"
            " statement above and original audit remain intact. The guide is not"
            " a learner solution or verified Galaxy unlock rule.\n\n")
    for i, (label, body) in enumerate(zip(labels, sections)):
        if label == "Learning Resources":
            text += f"### {label}\n\n" + "".join(
                f"- [{u.split('/')[2]} resource]({u})\n" for u in body.split(";")) + "\n"
        else:
            text += f"### {label}\n\n{body}\n\n"
    return text.encode("utf-8")


def execute(source: Path, output: Path) -> dict:
    if not (source / ".git").exists():
        raise ValueError("Official source must be a real clone with .git")
    upstream_commit = subprocess.check_output(
        ["git", "-C", str(source), "rev-parse", "HEAD"], text=True).strip()
    result: dict = {
        "upstream": "01-edu/Branch-AI", "upstream_commit": upstream_commit,
        "prefix_boundary": BOUNDARY.decode("utf-8").strip(),
        "subjects": {},
    }
    for name in SOURCE_NAMES:
        local = TARGET_NAMES[name]
        src = source / "subjects" / "ai" / name
        dst = output / local
        if not src.is_dir() or dst.exists():
            raise RuntimeError(f"{local}: official tree missing or destination already exists")
        if not (src / "README.md").is_file() or not (src / "audit" / "README.md").is_file():
            raise RuntimeError(f"{local}: canonical README or audit missing")
        shutil.copytree(src, dst, symlinks=False)
        pre = (dst / "README.md").read_bytes()
        audit = (dst / "audit" / "README.md").read_bytes()
        obj = {
            "upstream_directory": name,
            "local_directory": local,
            "upstream_exact_match": True,
            "local_original_readme": sha(pre),
            "local_original_audit": sha(audit),
            "official_upstream_readme": sha(pre),
            "official_upstream_audit": sha(audit),
            "assets": {},
        }
        for file in sorted(dst.rglob("*")):
            if file.is_file() and file.relative_to(dst).as_posix() not in ("README.md", "audit/README.md"):
                rel = file.relative_to(dst).as_posix()
                obj["assets"][rel] = sha(file.read_bytes())
        # The official statement is the exact prefix, no rstrip or rewriting.
        (dst / "README.md").write_bytes(pre + BOUNDARY + guide(local))
        result["subjects"][local] = obj
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    result = execute(args.source, args.output)
    args.manifest.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Restored {len(result['subjects'])} official AI trees, guides and assets; "
          f"commit {result['upstream_commit']}")
    for name, obj in result["subjects"].items():
        print(f"{name}: {len(obj['assets'])} additional original files, "
              f"source SHA {obj['local_original_readme']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
