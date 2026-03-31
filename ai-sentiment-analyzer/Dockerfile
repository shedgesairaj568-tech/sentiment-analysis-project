# 1. Use an official Python image
FROM python:3.11-slim

# 2. Set the working directory
WORKDIR /app

# 3. Copy only the requirements first
COPY requirements.txt .

# 4. Install requirements
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy everything in the current folder into /app
COPY . .

# 6. Expose ports
EXPOSE 8000
EXPOSE 8501

# 7. Use the direct paths. Since we are in /app, we just go into backend.
# 7. Start both. We use 'backend.main:app' because main.py is inside the backend folder.
CMD ["sh", "-c", "python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 & streamlit run app.py --server.port 8501 --server.address 0.0.0.0"]