import sys
import joblib
from features import get_features

if len(sys.argv) < 2:
    print('Usage: python3 check_url.py "http://example.com"')
    sys.exit()

model = joblib.load("model.pkl")

for url in sys.argv[1:]:
    chance = model.predict_proba([get_features(url)])[0][1]
    if chance >= 0.5:
        print(f"Suspicious ({chance * 100:.0f}% phishing)  {url}")
    else:
        print(f"Looks safe ({chance * 100:.0f}% phishing)  {url}")
