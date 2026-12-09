import joblib
import csv


vectorizer, nb_model = joblib.load(
    "ISTHISASCAM/brainrot_model.joblib"
)

sample_rot = input("Enter your thoughts: ").lower()

phrases = []

with open("ISTHISASCAM/data/brainrot_triggers.csv", newline="") as f:
    read = csv.reader(f)
    for row in read:
        phrase = row[0].strip().lower()
        phrases.append(phrase)

matches = [p for p in phrases if p in sample_rot]

if matches:
    print("holy moly ur brainrotted")
else:

    sample_tfidf = vectorizer.transform([sample_rot])

    prediction = nb_model.predict(sample_tfidf)[0]

    if prediction == "brainrotted":
        print("holy moly ur brainrotted")
    else:
        print("your brain is still intact theres no brainrot")