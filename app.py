import streamlit as st
import pandas as pd
import joblib

# Load Files
model = joblib.load("salary_model.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")

st.set_page_config(page_title="Salary Prediction")

st.title("💰 Salary Prediction App")

# ===========================
# User Inputs
# ===========================

age = st.number_input(
    "Age",
    min_value=18,
    max_value=65,
    value=25
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

education = st.selectbox(
    "Education Level",
    ["High School", "Bachelor", "Master", "PhD"]
)

job_title = st.selectbox(
    "Job Title",
    [
        "Software Engineer",
        "Data Analyst",
        "Manager",
        "HR",
        "Sales Executive"
    ]
)

experience = st.number_input(
    "Years of Experience",
    min_value=0.0,
    max_value=50.0,
    step=0.1
)

# ===========================
# Predict Button
# ===========================

if st.button("Predict Salary"):

    st.write("Age:", age)
    st.write("Gender:", gender)
    st.write("Education:", education)
    st.write("Job Title:", job_title)
    st.write("Experience:", experience)

    # Prediction code here