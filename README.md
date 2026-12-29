# Phishing URL Detector

A small machine learning project that looks at a URL and guesses if it's a phishing link or safe.

It doesn't visit the website. It only looks at how the URL is written, like how long it is, how many dots and hyphens it has, whether it uses an IP address instead of a name, and whether it has words like "login" or "verify" in it.

## How it works

1. `features.py` turns a URL into 11 numbers (length, dots, hyphens, digits, IP address, https, etc.)
2. `train.py` trains a Random Forest model on labeled URLs and prints the accuracy
3. `check_url.py` uses the trained model to check any URL you give it

## Dataset

I used the [Malicious URLs dataset](https://www.kaggle.com/datasets/sid321axn/malicious-urls-dataset) from Kaggle. It has URLs labeled as benign, phishing, defacement or malware. I only used the benign and phishing ones.

The dataset is not included in this repo because it's big. Download `malicious_phish.csv` and put it in this folder.

## How to run

```
pip install -r requirements.txt
python3 train.py
python3 check_url.py "http://paypa1-login.xyz/verify"
```

## Results

(add your accuracy and the top features here after training)

## What I'd improve next

- Add more features, like how random the domain name looks
- Try other models and compare them
- Check if the domain was registered very recently
- The dataset has some quirks, for example many safe URLs are saved without "http://", so the model might learn shortcuts
