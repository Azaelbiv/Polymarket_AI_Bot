# src/model_predictor.py
import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")

def train_dummy_model():
    texts = [
        "Victory expected", "Likely win", "Strong support",
        "Uncertain outcome", "Risk of loss", "Negative outlook"
    ]
    labels = [1,1,1,0,0,0]
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(texts)
    clf = LogisticRegression()
    clf.fit(X, labels)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump((vectorizer, clf), f)

def predict_from_text(text):
    if not os.path.exists(MODEL_PATH):
        train_dummy_model()
    with open(MODEL_PATH, "rb") as f:
        vectorizer, clf = pickle.load(f)
    X = vectorizer.transform([text])
    prob = clf.predict_proba(X)[0][1]
    return float(round(prob, 3))

print(predict_from_text(text="Likely win"))