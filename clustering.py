from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = [
 "digitalización de pymes",
 "proyectos de I+D",
 "contratación juvenil"
]

labels = [
 "digitalizacion",
 "innovacion",
 "empleo"
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = LogisticRegression()
model.fit(X, labels)

def classify(calls):
    for call in calls:  # call es ahora un dict
        text = call["original_text"]  # correcto
        # aquí va tu vectorizer y predicción
        X_new = vectorizer.transform([text])
        prediction = model.predict(X_new)[0]
        call["category"] = prediction

    return calls
