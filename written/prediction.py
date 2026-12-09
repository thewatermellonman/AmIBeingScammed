import joblib
import csv


vectorizer, nb_model = joblib.load(
    "written/brainrot_model.joblib"
)

sample_rot = input("Enter your thoughts: ").lower()

phrases = []

with open("data/brainrot_triggers.csv", newline="", encoding="utf-8") as f:
    read = csv.reader(f)
    for row in read:
        if not row:
            continue
        phrase = row[0].strip().lower()
        if phrase:
            phrases.append(phrase)

matches = [p for p in phrases if p in sample_rot]

if matches:
    print("holy moly ur brainrotted")
else:

    sample_tfidf = vectorizer.transform([sample_rot])

    prediction = nb_model.predict(sample_tfidf)[0]

    if prediction == "brainrotted":
        print("brainrot")
    else:
        print("No brainrot")