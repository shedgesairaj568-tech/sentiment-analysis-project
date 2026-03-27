from fastapi import FastAPI
import joblib

# Create FastAPI app
app = FastAPI()

# Load model and vectorizer
model = joblib.load("../model/model.pkl")
vectorizer = joblib.load("../model/vectorizer.pkl")

# Home route
@app.get("/")
def home():
    return {"message": "AI Sentiment API is running"}

# Prediction route
@app.post("/predict")
def predict(text: str):

    vec = vectorizer.transform([text])
    prediction = model.predict(vec)[0]

    if prediction == 1:
        result = "Positive"
    else:
        result = "Negative"

    return {"prediction": result}