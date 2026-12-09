import joblib


vectorizer, nb_model = joblib.load(
    "ISTHISASCAM/brainrot_model.joblib"
)

sample_rot = input("Enter your thoughts: ")



sample_tfidf = vectorizer.transform([sample_rot])

prediction = nb_model.predict(sample_tfidf)[0]

print(prediction)

if prediction == "brainrotted":
    print("holy moly ur brainrotted")
else:
    print("your brain is still intact theres no brainrot")