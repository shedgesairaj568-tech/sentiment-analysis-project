import streamlit as st
import joblib
import os

# 1. Load the model directly in the UI
# This avoids the "Connection Error" entirely
@st.cache_resource
def load_model():
    model = joblib.load('model/model_final.pkl')
    vectorizer = joblib.load('model/vectorizer_final.pkl')
    return model, vectorizer

model, vectorizer = load_model()

st.title("⚖️ Sentiment Analysis Engine")

user_input = st.text_area("Enter text for analysis:")

if st.button("Analyze Sentiment"):
    if user_input:
        # 2. Run prediction directly here
        prediction = model.predict(vectorizer.transform([user_input]))[0]
        label = "Positive" if prediction == 1 else "Negative"
        
        st.success(f"Sentiment: {label}")
    else:
        st.warning("Please enter some text.")