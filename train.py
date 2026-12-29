import sys
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

from features import get_features, FEATURE_NAMES

csv_file = sys.argv[1] if len(sys.argv) > 1 else "malicious_phish.csv"

print("Loading", csv_file)
data = pd.read_csv(csv_file)

# keep only safe and phishing urls
data = data[data["type"].isin(["benign", "phishing"])]
print("Using", len(data), "urls")

X = [get_features(url) for url in data["url"]]
y = (data["type"] == "phishing").astype(int)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
print("\nAccuracy:", round(accuracy_score(y_test, predictions) * 100, 2), "%")
print(classification_report(y_test, predictions, target_names=["safe", "phishing"]))

print("Most important features:")
ranked = sorted(zip(FEATURE_NAMES, model.feature_importances_), key=lambda x: x[1], reverse=True)
for name, score in ranked:
    print(f"  {name}: {score:.3f}")

joblib.dump(model, "model.pkl")
print("\nSaved model to model.pkl")
