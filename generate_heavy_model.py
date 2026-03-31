import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# 1. Larger Dataset to increase file size and accuracy
data = {
    'text': [
        'I love this!', 'Absolutely wonderful', 'Great experience', 'Fantastic service',
        'Best purchase ever', 'Highly recommended', 'Excellent quality', 'Love it',
        'I hate this', 'Horrible quality', 'Worst ever', 'Very disappointed',
        'Awful experience', 'Terrible service', 'Waste of money', 'Do not buy',
        'It was okay', 'Average product', 'Not bad', 'Could be better',
        'Decent for the price', 'Satisfactory', 'Regular item', 'Neutral feeling'
    ],
    'sentiment': [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0]
}
df = pd.DataFrame(data)

# 2. Train the AI
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['text'])
model = LogisticRegression()
model.fit(X, df['sentiment'])

# 3. SAVE - Using your specific names
joblib.dump(model, "model_final.pkl")
joblib.dump(vectorizer, "vectorizer_final.pkl")

print("✅ 'Heavy' Files Created Locally!")