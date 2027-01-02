Amazon Product Review Sentiment Analysis (Week 3 Project)

An intermediate machine learning project using Python, Pandas, and Scikit-learn to classify product reviews as positive or negative using TF-IDF vectorization and Logistic Regression.

Files

product_reviews.csv — Sample dataset of 60 labeled product reviews (30 positive, 30 negative).

sentiment_analysis.py — Text cleaning, TF-IDF vectorization, train/test split, model training, accuracy evaluation, and sample review prediction script.

Features

Cleans review text (lowercasing, removing punctuation/numbers, collapsing whitespace).

Converts cleaned text into numeric features using TfidfVectorizer (fit strictly on training data to avoid data leakage).

Splits data into 75% training and 25% testing sets with stratified sampling.

Trains a LogisticRegression classifier and prints accuracy plus a classification report.

Tests the trained model on 2 new sample reviews (one positive, one negative).

How to Run

Option 1: Google Colab

Open Google Colab and create a new notebook.

Upload product_reviews.csv using the Files icon on the left sidebar.

Paste the contents of sentiment_analysis.py into a code cell and run it (Shift + Enter).

Option 2: VS Code / Terminal

pip install pandas scikit-learn
python sentiment_analysis.py


Sample Reviews Tested

"Battery life is fantastic and the build quality feels super premium!"

"Broke after two days, terrible quality and completely useless."
