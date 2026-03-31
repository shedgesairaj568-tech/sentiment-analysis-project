import streamlit as st
import requests

# Set page title
st.set_page_config(page_title="Sentiment Analyzer Pro", page_icon="⚖️")

st.title("⚖️ Sentiment Analysis Engine")
st.write("Professional-grade sentiment classification via FastAPI Backend.")

# --- API CONNECTION ---
# This is the address where your FastAPI is running (Terminal 1)
API_URL = "http://127.0.0.1:8000/predict"

# --- USER INTERFACE ---
user_input = st.text_area("Enter text for analysis:", placeholder="The product quality was exceptional...")

if st.button("Analyze Sentiment", type="primary"):
    if user_input.strip() == "":
        st.warning("Please enter some text first.")
    else:
        try:
            # 1. Send request to the FastAPI backend
            with st.spinner('Sending data to API...'):
                response = requests.post(API_URL, json={"text": user_input})
                
            # 2. Check if the API responded correctly
            if response.status_code == 200:
                result = response.json()
                prediction = result["prediction"]
                
                if prediction == "Positive":
                    st.success(f"**Result:** Positive Sentiment 😊")
                else:
                    st.error(f"**Result:** Negative Sentiment 😞")
            else:
                st.error(f"API Error: Received status code {response.status_code}")
                
        except Exception as e:
            st.error(f"Connection Error: Could not reach the backend server. Make sure FastAPI is running!")

st.divider()
st.caption("Architecture: Streamlit (Frontend) <--> FastAPI (Backend) | Capstone Phase 3")