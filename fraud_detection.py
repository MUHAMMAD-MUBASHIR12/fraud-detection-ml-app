import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("fraud_detection_model.pkl")

# UI
st.title("Fraud Detection Model")
st.markdown("Please enter the transaction details to predict if it is fraudulent or not.")
st.divider()

# Inputs
transaction_type = st.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", " CASH_OUT","DEPOSIT"])
amount = st.number_input("Amount", min_value=0.0, value=1000.0)
oldbalanceOrg = st.number_input("Old Balance (sender)", min_value=0.0, value=10000.0)
newbalanceOrig = st.number_input("New Balance (sender)", min_value=0.0, value=9000.0)
oldbalanceDest = st.number_input("Old Balance (receiver)", min_value=0.0, value=0.0)
newbalanceDest = st.number_input("New Balance (receiver)  ", min_value=0.0, value=0.0)


# Prediction
if st.button("Predict"):

    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    prediction = model.predict(input_data)[0]

    st.subheader(f"Prediction: '{int(prediction)}'")

    if prediction == 1:
        st.error("Fraudulent Transaction ❌")
    else:
        st.success("Legitimate Transaction ✅")