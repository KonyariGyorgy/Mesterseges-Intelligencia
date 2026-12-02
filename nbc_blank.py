# Goal: Use Naive Bayes to classify movie reviews as positive or negative

# 1. Import necessary libraries
import json
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report
import re

def cleanhtml(raw_html):
    CLEANR = re.compile('<.*?>|&([a-z0-9]+|#[0-9]{1,6}|#x[0-9a-f]{1,6});')
    cleantext = re.sub(CLEANR, '', raw_html)
    return cleantext

# 2. Load your dataset
with open("aclIMDB_train.json") as file:
    train_data = json.load(file)
# Also load test set
with open("aclIMDB_test.json") as file:
    test_data = json.load(file)

# 3. Separate texts and labels
train_data = [x for x in test_data if(isinstance(x["text"], str))]

x_train = [cleanhtml(x["text"]) for x in train_data]
y_train = [x["label"] for x in train_data]
x_test = [cleanhtml(x["text"]) for x in test_data]
y_test = [x["label"] for x in test_data]

# 4. Vectorize the text
vectorizer = CountVectorizer(stop_words="english", max_features = 5000)

x_train_vec = vectorizer.fit_transform(x_train)
x_test_vec = vectorizer.transform(x_test)

# 5. Train a Naive Bayes classifier
model = MultinomialNB()

model.fit(x_train_vec, y_train)

y_preds = model.predict(x_test_vec)

# 6. Make predictions and evaluate
print(classification_report(y_test, y_preds))

# 7. Try other classifiers