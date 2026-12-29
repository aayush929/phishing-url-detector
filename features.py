import re
from urllib.parse import urlparse

SUSPICIOUS_WORDS = ["login", "verify", "secure", "account", "update", "bank", "signin", "paypal", "confirm", "password"]


def get_features(url):
    url = url.strip().lower()
    if not url.startswith("http"):
        host_part = "http://" + url
    else:
        host_part = url
    host = urlparse(host_part).netloc

    features = [
        len(url),
        len(host),
        url.count("."),
        url.count("-"),
        url.count("/"),
        sum(c.isdigit() for c in url),
        1 if "@" in url else 0,
        1 if re.search(r"\d+\.\d+\.\d+\.\d+", host) else 0,
        1 if url.startswith("https") else 0,
        host.count("."),
        sum(word in url for word in SUSPICIOUS_WORDS),
    ]
    return features


FEATURE_NAMES = [
    "url_length",
    "host_length",
    "dots",
    "hyphens",
    "slashes",
    "digits",
    "has_at",
    "has_ip",
    "uses_https",
    "subdomains",
    "suspicious_words",
]
