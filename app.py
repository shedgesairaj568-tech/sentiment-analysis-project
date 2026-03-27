import streamlit as st
import requests

st.title("AI Sentiment Analyzer")

text = st.text_input("Enter text")

if st.button("Predict"):
    
    response = requests.post(
        "http://127.0.0.1:8000/predict",
        params={"text": text}
    )

    result = response.json()

    st.write("Prediction:", result["prediction"])