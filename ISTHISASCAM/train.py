import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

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