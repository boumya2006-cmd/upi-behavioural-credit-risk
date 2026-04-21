import streamlit as st
import pandas as pd
import numpy as np
import pickle

# =========================
# 🚀 PAGE CONFIG
# =========================
st.set_page_config(page_title="UPI Risk Dashboard", layout="wide")

st.title("💳 UPI Behavioural Credit Risk")

# =========================
# 📥 LOAD MODEL (FAST PKL)
# =========================
try:
    model = pickle.load(open("model.pkl", "rb"))
except:
    st.warning("⚠️ Model file not found. Using smart logic only.")
    model = None

# =========================
# 🎛️ USER INPUT (SLIDERS)
# =========================
st.sidebar.header("🔍 Predict User Risk")

amount = st.sidebar.slider("Transaction Amount (₹)", 10, 10000, 2000)
hour = st.sidebar.slider("Transaction Hour", 0, 23, 12)
weekend = st.sidebar.selectbox("Weekend Transaction?", ["No", "Yes"])

weekend_val = 1 if weekend == "Yes" else 0

# =========================
# 🎯 PREDICTION BUTTON
# =========================
if st.sidebar.button("Predict Risk"):

    # =========================
    # 🤖 MODEL PREDICTION (if available)
    # =========================
    if model:
        input_data = pd.DataFrame({
            'amount':[amount],
            'hour':[hour],
            'is_weekend':[weekend_val]
        })

        pred_model = model.predict(input_data)[0]
    else:
        pred_model = 0

    # =========================
    # 🔥 SMART BUSINESS LOGIC
    # =========================
    risk_score = 0

    if amount > 8000:
        risk_score += 2
    elif amount > 4000:
        risk_score += 1

    if hour >= 23 or hour <= 5:
        risk_score += 2

    if weekend_val == 1:
        risk_score += 1

    # Final decision
    if risk_score >= 3:
        final_pred = 1
    else:
        final_pred = 0

    # =========================
    # 📊 RESULT
    # =========================
    st.subheader("📊 Risk Result")

    if final_pred == 1:
        st.error("🚨 HIGH RISK USER")
    else:
        st.success("✅ LOW RISK USER")

    # =========================
    # 🧠 CUSTOMER SUMMARY
    # =========================
    st.subheader("🧠 Customer Summary")

    summary = []

    if amount > 8000:
        summary.append("Very high transaction amount")
    elif amount > 4000:
        summary.append("Moderate to high spending")
    else:
        summary.append("Low spending behaviour")

    if hour >= 23 or hour <= 5:
        summary.append("Unusual transaction timing (late night / early morning)")

    if weekend_val == 1:
        summary.append("Weekend transaction behaviour")

    if len(summary) == 0:
        summary.append("Normal transaction behaviour")

    for s in summary:
        st.write("•", s)

    # =========================
    # 📌 FINAL INTERPRETATION
    # =========================
    st.subheader("📌 Final Interpretation")

    if final_pred == 1:
        st.write("⚠️ This user shows **risky financial behaviour** based on transaction patterns.")
    else:
        st.write("✅ This user shows **stable and low-risk financial behaviour**.")

# =========================
# 🎯 FOOTER
# =========================
st.markdown("---")
st.caption("MBA ABA Project | UPI Behavioural Credit Risk Model")