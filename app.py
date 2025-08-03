import streamlit as st
import pandas as pd
import requests

# Title
st.title("🛒 Sales Prediction Dashboard")

# Description
st.markdown("""
Upload your CSV file below to predict **future sales** using a trained machine learning model.  
Make sure your file has the same columns as expected by the model (like `Category`, `Discount`, `State`, etc.).
""")

# File uploader
uploaded_file = st.file_uploader("📁 Upload your input CSV file", type=["csv"])

# Predict on upload
if uploaded_file is not None:
    input_data = pd.read_csv(uploaded_file)
    
    # Show uploaded data
    st.subheader("📊 Uploaded Data Preview")
    st.dataframe(input_data.head())

    # Send data to Flask API
    try:
        response = requests.post("http://localhost:5000/predict", json=input_data.to_dict(orient='records'))
        if response.status_code == 200:
            prediction = response.json()['prediction']
            st.subheader("🔮 Predicted Sales")
            input_data['Predicted Sales'] = prediction
            st.write(input_data)
        else:
            st.error("❌ API Error: " + response.text)
    except requests.exceptions.ConnectionError:
        st.error("⚠️ Could not connect to the Flask server. Make sure it's running on port 5000.")