import pandas as pd
import numpy as np
import re
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

# 1. Feature Extraction Function (The most important part)
def extract_features(url):
    url = str(url)
    features = []
    features.append(len(url))                      # Length of URL
    features.append(url.count('.'))                # Number of dots
    features.append(url.count('-'))                # Number of hyphens
    features.append(url.count('@'))                # Presence of @ (used in phishing)
    features.append(1 if 'https' in url else 0)    # Protocol
    features.append(len(re.findall(r'[?&=%]', url))) # Special characters
    features.append(1 if re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', url) else 0) # IP present
    features.append(url.count('www'))              # Count of www
    return features

print("--- Starting Advanced Training ---")

# 2. Load and Sample
df = pd.read_csv('malicious_phish.csv')
df = df.sample(n=100000, random_state=42) # 100k rows for high accuracy

# 3. Process Features
print("Extracting features from 100,000 URLs...")
X = np.array([extract_features(u) for u in df['url']])
y = df['type']

# 4. Train Model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("Training Random Forest Classifier...")
model = RandomForestClassifier(n_estimators=100, n_jobs=-1, random_state=42)
model.fit(X_train, y_train)

# 5. Save Confusion Matrix for the UI
fig, ax = plt.subplots(figsize=(10, 8))
ConfusionMatrixDisplay.from_estimator(model, X_test, y_test, ax=ax, cmap='Blues')
plt.savefig('confusion_matrix.png')

# 6. Save Model
joblib.dump(model, 'url_model.pkl')
print(f"--- Success! Accuracy: {model.score(X_test, y_test):.2%} ---")