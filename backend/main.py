from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os

# Initialize the API
app = FastAPI(title="Sentiment Analysis API")

# Load the AI assets
model = joblib.load("../model_final.pkl")
vectorizer = joblib.load("../vectorizer_final.pkl")

# Data validation using Pydantic
class TextRequest(BaseModel):
    text: str

# Endpoint 1: Health Check (Required for Cloud Hosting)
@app.get("/health")
def health_check():
    return {"status": "200 OK", "message": "API is alive and healthy"}

# Endpoint 2: Prediction
@app.post("/predict")
def predict_sentiment(request: TextRequest):
    # Process text
    transformed = vectorizer.transform([request.text])
    prediction = model.predict(transformed)[0]
    
    # Return JSON response
    sentiment = "Positive" if prediction == 1 else "Negative"
    return {
        "input_text": request.text,
        "prediction": sentiment,
        "status_code": 200
    }