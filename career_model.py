import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

df = pd.read_csv("students.csv")

X = df.drop("Career", axis=1)
y = df["Career"]

le = LabelEncoder()
y = le.fit_transform(y)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, "career_model.pkl")
joblib.dump(le, "label_encoder.pkl")

print("Model Trained Successfully!")