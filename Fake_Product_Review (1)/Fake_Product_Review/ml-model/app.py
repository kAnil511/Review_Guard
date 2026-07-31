from flask import Flask, request, jsonify
import joblib
import re
import nltk
from nltk.corpus import stopwords

# Download stopwords only if not available
try:
    stop_words = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    stop_words = set(stopwords.words("english"))

app = Flask(__name__)

# Load model and vectorizer
model = joblib.load("fake_review_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return " ".join(words)

@app.route("/")
def home():
    return "Fake Review Detection API is Running!"

@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    review = data.get("review", "")

    clean_review = clean_text(review)

    review_vector = vectorizer.transform([clean_review])

    prediction = model.predict(review_vector)[0]

    confidence = max(model.predict_proba(review_vector)[0]) * 100

    return jsonify({
        "prediction": prediction,
        "confidence": round(confidence, 2)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)