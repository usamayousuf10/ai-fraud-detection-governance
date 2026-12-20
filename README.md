# AI-Based Fraud Detection Governance MVP

**Course:** AI Governance and Risk Management  
**Project:** Governance Framework for AI-Based Fraud Detection Systems  
**Author:** Usama Yousuf Khan (Roll No. 25K-7633)

## Purpose
This repository contains an educational, reproducible prototype supporting a governance study of AI-based card/digital-payment fraud detection. It generates synthetic transaction records, trains a baseline classifier, calculates performance measures, performs a limited group-level error audit, and displays results in a Streamlit dashboard.

> **Safety and scope:** All data are synthetic. This is not a banking product, production fraud engine, legal compliance certification, or a basis for real transaction decisions.

## Project structure
- `src/generate_data.py` — reproducible synthetic data generator
- `src/train_evaluate.py` — model training and evaluation
- `app.py` — governance dashboard
- `data/risk_register.csv` — starter AI risk register
- `reports/` — generated metrics and group audit output
- `requirements.txt` — Python dependencies

## Setup
Use Python 3.10 or newer.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python src/generate_data.py
python src/train_evaluate.py
streamlit run app.py
```

Open the local URL printed by Streamlit.

## Method
The synthetic generator creates transaction features (amount, recent transaction velocity, distance from usual location, night-time flag, international flag and new-device flag). It also creates an audit-only group label. That group label is intentionally excluded from model features and is used only to demonstrate group-level error analysis.

A Random Forest classifier is trained with a stratified holdout split. The demonstration reports precision, recall, F1, ROC-AUC and false-positive rate at a 0.50 threshold. The group audit reports false-positive rate, recall and approval rate by illustrative group.

## Governance interpretation
- Precision and recall must be considered together.
- False positives can inconvenience legitimate customers; false negatives can permit fraud.
- Group-level gaps are prompts for investigation, not automatic proof of unfairness.
- Real-world fairness analysis requires lawful data, sufficient sample sizes, confidence intervals, context and expert review.
- A production system would also need privacy impact assessment, security testing, independent validation, human oversight, change management, incident response and institutional approval.

## Limitations
The data-generating process is artificial and simplified. Results do not establish real-world effectiveness, regulatory compliance, fairness, or suitability for any bank. Thresholds and risk scores are illustrative.

## Academic integrity and contribution
Review every source file, run the project yourself, make and document your own modifications, and be prepared to explain the feature choices, train/test split, metrics, limitations and governance controls. Follow your instructor's policy for acknowledging AI assistance. Do not claim that generated code was written entirely without assistance.

## Suggested future work
1. Compare logistic regression and tree-based baselines.
2. Add calibration and threshold-cost analysis.
3. Add confidence intervals to group metrics.
4. Add model-drift simulation and alerting.
5. Add an approval workflow and incident log.
"# ai-fraud-detection-governance" 
