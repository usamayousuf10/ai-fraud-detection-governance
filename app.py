"""Streamlit governance dashboard for the synthetic fraud model."""
import json, os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Fraud AI Governance Dashboard",layout="wide")
st.title("AI-Based Fraud Detection Governance Dashboard")
st.caption("Educational MVP using synthetic data only — not for real payment decisions.")

if not os.path.exists("reports/metrics.json"):
    st.warning("Run the data generation and model evaluation scripts first.")
    st.code("python src/generate_data.py\npython src/train_evaluate.py\nstreamlit run app.py")
    st.stop()

with open("reports/metrics.json") as f: m=json.load(f)
c1,c2,c3,c4=st.columns(4)
c1.metric("Precision",f"{m['precision']:.3f}")
c2.metric("Recall",f"{m['recall']:.3f}")
c3.metric("F1 score",f"{m['f1']:.3f}")
c4.metric("ROC-AUC",f"{m['roc_auc']:.3f}")
st.subheader("Confusion matrix")
st.write({"True negatives":m["true_negative"],"False positives":m["false_positive"],
          "False negatives":m["false_negative"],"True positives":m["true_positive"]})
st.subheader("Illustrative group-level audit")
fair=pd.DataFrame(m["group_audit"])
st.dataframe(fair,use_container_width=True)
st.bar_chart(fair.set_index("group")[["false_positive_rate","recall"]])
st.subheader("Governance interpretation")
st.markdown("""
- A false positive represents a legitimate transaction incorrectly flagged by the model.
- A false negative represents a fraudulent transaction not detected.
- Group-level differences are diagnostic signals, not proof of discrimination or causation.
- The audit-only group field is excluded from model training and prediction.
- Before real deployment, validate lawful data use, sample sizes, uncertainty, operational thresholds,
  human review, security, privacy and applicable regulation.
""")
st.subheader("Risk governance checklist")
items=[
"Named business and model owner assigned",
"Data provenance, quality and retention documented",
"Independent model validation completed",
"Fairness and customer-impact assessment reviewed",
"Reason codes and customer dispute process tested",
"Security threat model and incident playbook approved",
"Monitoring thresholds and rollback process approved"
]
for item in items: st.checkbox(item)
