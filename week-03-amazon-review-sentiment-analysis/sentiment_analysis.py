# Week 3 — Amazon Product Review Sentiment Analysis
# Loads labeled product reviews, cleans text, converts text to TF-IDF vectors,
# splits into train/test sets, trains a Logistic Regression classifier, prints
# accuracy, and predicts sentiment on 2 new sample reviews.

import re
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


def clean_text(text):
    """Lowercase text, remove punctuation/numbers, and collapse extra spaces."""
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def main():
    # Step 1: Load the product reviews CSV
    df = pd.read_csv("product_reviews.csv")
    df = df.dropna(subset=["Review_Text", "Sentiment"])
    print(f"Loaded {len(df)} reviews.")
    print("Label distribution:")
    print(df["Sentiment"].value_counts())

    # Step 2: Clean the review text
    df["Cleaned_Review"] = df["Review_Text"].apply(clean_text)

    # Step 3: Split into training and testing sets (75% train, 25% test)
    X_train_text, X_test_text, y_train, y_test = train_test_split(
        df["Cleaned_Review"],
        df["Sentiment"],
        test_size=0.25,
        random_state=42,
        stratify=df["Sentiment"],
    )

    # Convert text into numeric TF-IDF features (fit only on training data)
    vectorizer = TfidfVectorizer(stop_words="english", max_features=1000)
    X_train = vectorizer.fit_transform(X_train_text)
    X_test = vectorizer.transform(X_test_text)

    # Step 4: Train a simple Scikit-learn classifier
    model = LogisticRegression(random_state=42)
    model.fit(X_train, y_train)

    # Step 5: Evaluate accuracy and print classification report
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\nModel Accuracy: {accuracy * 100:.2f}%\n")
    print("Classification Report:")
    print(classification_report(y_test, y_pred))

    # Step 6: Test the trained model on 2 new sample reviews
    sample_reviews = [
        "Battery life is fantastic and the build quality feels super premium!",
        "Broke after two days, terrible quality and completely useless.",
    ]
    cleaned_samples = [clean_text(r) for r in sample_reviews]
    sample_vectors = vectorizer.transform(cleaned_samples)
    sample_predictions = model.predict(sample_vectors)

    print("=== Predictions on New Sample Reviews ===")
    for review, pred in zip(sample_reviews, sample_predictions):
        print(f"Review    : {review}")
        print(f"Sentiment : {pred.upper()}\n")


if __name__ == "__main__":
    main()