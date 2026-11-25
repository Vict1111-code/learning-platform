#!/usr/bin/env python3
"""Protect the FIVE pre-existing local AI statement/audit versions and learning guides.

These local sources are *not* asserted to be byte-equal to the latest official
01-edu/Branch-AI originals. SOURCE-MANIFEST tracks both identities separately.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1] / "curriculum" / "09-Artificial-Intelligence"
LEGACY = {"credit-scoring", "emotions-detector", "kaggle-titanic", "nlp-scraper", "sp500-strategies"}
OFFICIAL = {"backtesting-on-the-sp500", "classification-with-scikit-learn", "data-wrangling-with-pandas", "forest-cover-type-prediction", "keras", "keras-2", "linear-regression-with-scikit-learn", "machine-learning-pipeline", "model-selection-methodology", "natural-language-processing", "natural-language-processing-with-spacy", "neural-networks", "numpy", "pandas", "time-series-with-pandas", "train-and-evalute-machine-learning-models", "visualizations"}
SUBJECTS = LEGACY | OFFICIAL
ASSETS = {"backtesting-on-the-sp500/data/fundamentals.csv", "backtesting-on-the-sp500/data/sp500.csv", "backtesting-on-the-sp500/data/stock_prices.csv", "backtesting-on-the-sp500/images/w1_weekend_plot_pnl.png", "classification-with-scikit-learn/data/breast-cancer-wisconsin.data", "classification-with-scikit-learn/data/breast-cancer-wisconsin.names", "classification-with-scikit-learn/w2_day2_ex2_q1.png", "classification-with-scikit-learn/w2_day2_ex3_q1.png", "classification-with-scikit-learn/w2_day2_ex3_q3.png", "classification-with-scikit-learn/w2_day2_ex3_q5.png", "classification-with-scikit-learn/w2_day2_ex3_q6.png", "forest-cover-type-prediction/images/w2_weekend_confusion_matrix.png", "forest-cover-type-prediction/images/w2_weekend_learning_curve.png", "keras-2/auto-mpg.csv", "linear-regression-with-scikit-learn/w2_day01_linear_regression_video.gif", "linear-regression-with-scikit-learn/w2_day1_ex2_q1.png", "linear-regression-with-scikit-learn/w2_day1_ex2_q3.png", "linear-regression-with-scikit-learn/w2_day1_ex5_q1.png", "linear-regression-with-scikit-learn/w2_day1_ex5_q5.png", "linear-regression-with-scikit-learn/w2_day1_ex5_q6.png", "linear-regression-with-scikit-learn/w2_day1_ex5_q8.png", "machine-learning-pipeline/data/breast-cancer.csv", "machine-learning-pipeline/data/breast_cancer_readme.txt", "model-selection-methodology/w2_day5_ex5_q1.png", "model-selection-methodology/w2_day5_ex5_q2.png", "natural-language-processing-with-spacy/resources/news_amazon.txt", "natural-language-processing-with-spacy/w3day05ex1_plot.png", "neural-networks/w3_day1_neural_network.png", "neural-networks/w3_day1_neuron.png", "numpy/data/model_forecasts.txt", "numpy/data/winequality-red.csv", "numpy/data/winequality.names", "pandas/data/Ecommerce_purchases.txt", "pandas/data/iris.csv", "pandas/data/iris.data", "time-series-with-pandas/data/AAPL.csv", "train-and-evalute-machine-learning-models/w2_day4_ex4_q3.png", "visualizations/w1day03_ex1_plot1.png", "visualizations/w1day03_ex2_plot1.png", "visualizations/w1day03_ex3_plot1.png", "visualizations/w1day03_ex4_plot1.png", "visualizations/w1day03_ex5_plot1.png", "visualizations/w1day03_ex6_plot1.png", "visualizations/w1day03_ex7_plot1.png"}

BOUNDARY = b"\n---\n\n## Reconstruction learning guide"
HEADINGS = (
    "Prerequisites", "Skills, Tech Stack & Concepts",
    "Suggested implementation milestones", "Independent test matrix",
    "Source and dependency caveats", "Learning Resources",
)
LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
FENCE = re.compile(r"(?ms)^\s*```[^\n]*\n.*?^\s*```\s*$")
DOCS = ("INDEX.md", "PROVENANCE.md", "QUESTS.md", "PREREQUISITES.md", "VALIDATION.md")


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def local_links(file: Path, body: str, findings: list[str]) -> None:
    for match in LINK.finditer(FENCE.sub("", body)):
        raw = match.group(1).strip("<>")
        href = raw.split("#", 1)[0].split("?", 1)[0]
        if not href or href.startswith(("https:", "http:", "mailto:", "data:", "tel:")):
            continue
        if not (file.parent / href).resolve().exists():
            findings.append(f"{file.relative_to(BASE)}: broken relative link {href}")


def main() -> int:
    manifest = json.loads((BASE / "SOURCE-MANIFEST.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    if set(manifest.get("subjects", {})) != SUBJECTS:
        errors.append("AI source roster must match twenty-two verified parent subjects")
    if set(manifest.get("assets", {})) != ASSETS:
        errors.append("AI original asset roster must match forty-four pinned files")
    for name in sorted(SUBJECTS):
        statement = BASE / name / "README.md"
        audit = BASE / name / "audit" / "README.md"
        archived = BASE / name / "_from-Branch-AI-repo" / "README.md"
        if not statement.is_file() or not audit.is_file() or (name in LEGACY and not archived.is_file()):
            errors.append(f"{name}: missing statement, audit or preserved Branch-AI reference")
            continue
        content = statement.read_bytes()
        parts = content.split(BOUNDARY)
        expected = manifest.get("subjects", {}).get(name, {})
        if len(parts) != 2:
            errors.append(f"{name}: expected exactly one learning-guide boundary")
        if blob_sha(parts[0]) != expected.get("local_original_readme"):
            errors.append(f"{name}: pre-enrichment local statement Git blob mismatch")
        if blob_sha(audit.read_bytes()) != expected.get("local_original_audit"):
            errors.append(f"{name}: existing local peer-audit Git blob mismatch")
        if name in LEGACY:
            if blob_sha(archived.read_bytes()) != expected.get("preserved_branch_ai_copy_readme"):
                errors.append(f"{name}: preserved upstream-reference copy modified")
            if expected.get("upstream_exact_match") is not False:
                errors.append(f"{name}: provenance must not falsely certify current official equivalence")
        else:
            if expected.get("upstream_exact_match") is not True:
                errors.append(f"{name}: imported official source must be identified as exact")
            if expected.get("local_original_readme") != expected.get("official_upstream_readme"):
                errors.append(f"{name}: imported statement SHA differs from official expected SHA")
            if expected.get("local_original_audit") != expected.get("official_upstream_audit"):
                errors.append(f"{name}: imported audit SHA differs from official expected SHA")
        if not expected.get("official_upstream_readme") or not expected.get("official_upstream_audit"):
            errors.append(f"{name}: missing independent upstream hash documentation")
        if len(parts) == 2:
            guide = parts[1].decode("utf-8")
            for heading in HEADINGS:
                if not re.search(r"(?m)^### " + re.escape(heading) + r"\s*$", guide):
                    errors.append(f"{name}: missing guide section {heading}")
            local_links(statement, guide, errors)
        local_links(statement, parts[0].decode("utf-8"), warnings)
        local_links(audit, audit.read_text(encoding="utf-8"), warnings)
    for rel in sorted(ASSETS):
        file = BASE / rel
        if not file.is_file() or blob_sha(file.read_bytes()) != manifest.get("assets", {}).get(rel):
            errors.append(f"{rel}: original dataset missing or modified")
    for doc in DOCS:
        file = BASE / doc
        if not file.is_file():
            errors.append(f"{doc}: missing track documentation")
        else:
            local_links(file, file.read_text(encoding="utf-8"), errors)
    print(f"AI track gate: {len(LEGACY)} adapted + {len(OFFICIAL)} official statements/audits, {len(ASSETS)} data files; "
          f"{len(errors)} errors, {len(warnings)} historical link warnings")
    for item in errors:
        print("ERROR:", item)
    for item in warnings:
        print("WARN:", item)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
