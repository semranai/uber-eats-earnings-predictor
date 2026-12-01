
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Uber Eats Earnings Predictor",
    page_icon="🚗",
    layout="wide"
)

model = joblib.load("uber_model.pkl")

st.title("Uber Eats Earnings Predictor")

st.write("Estimate your weekly earnings based on online hours.")

hours = st.number_input(
    "Enter your weekly online hours",
    min_value=0.0,
    max_value=80.0,
    value=40.0,
    step=1.0
)

if st.button("Predict Earnings"):

    new_week = pd.DataFrame({
        "Online Hours": [hours]
    })

    prediction = model.predict(new_week)

    st.metric(
        "Estimated Weekly Earnings",
        f"${prediction.item():,.2f}"
    )



st.divider()

st.subheader("Model Performance")

col1, col2, col3 = st.columns(3)

col1.metric("MAE", "$38.64")
col2.metric("RMSE", "$45.95")
col3.metric("R² Score", "0.6018")

st.caption("Evaluation based on 8 historical testing weeks.")
