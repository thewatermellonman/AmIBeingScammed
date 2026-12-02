import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.naive_bayes import MultinomialNB

df = pd.read_csv(
    'ISTHISASCAM/data/SMSSpamCollection', 
    sep="\t", 
    header=None,
    names=["label", "message"]
)

print(df.head())
print(df.info())

train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)


vectorizer = TfidfVectorizer(
    stop_words='english', 
    max_df=0.85, 
    min_df=2
)

X_train_tfidf = vectorizer.fit_transform(train_df['message'])
X_test_tfidf = vectorizer.transform(test_df['message'])


print(X_train_tfidf.shape)
print(X_test_tfidf.shape)

nb_model = MultinomialNB(alpha=1.0)
nb_model.fit(X_train_tfidf, train_df["label"])

y_pred = nb_model.predict(X_test_tfidf)

print("\nConfusion Matrix:")
print(classification_report(test_df["label"], y_pred))

sample_sms = input("Scam or Ham?")
sample_tfidf = vectorizer.transform([sample_sms])
print("sample prediction:", nb_model.predict(sample_tfidf)[0])