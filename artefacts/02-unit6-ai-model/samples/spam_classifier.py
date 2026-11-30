# This script is a basic spam classifier using Naive Bayes and a small dataset
# Sample provided by the module (Unit 6 formative)

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# Sample training data
emails = [
    'Win a free prize now',
    'Call this number for free cash',
    'Hi John, just checking in for our meeting',
    'Can we reschedule our lunch tomorrow?',
    'You have been selected to receive a free iPhone'
]

labels = [1, 1, 0, 0, 1]  # 1 = spam, 0 = not spam

# Create a text processing and classification pipeline
model = Pipeline([
    ('vectorizer', CountVectorizer()),
    ('classifier', MultinomialNB())
])

# Train the model
model.fit(emails, labels)

# Test the model
test_email = ['Hello, can we talk tomorrow?']
prediction = model.predict(test_email)

print("Spam" if prediction[0] == 1 else "Not Spam")
