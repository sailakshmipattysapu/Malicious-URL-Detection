# 🛡️ SafeLink AI: Advanced Malicious URL Detector

**SafeLink AI** is a professional-grade cybersecurity tool designed to detect and analyze malicious URLs in real-time. By combining **Machine Learning (Random Forest)** with a **Global Reputation Engine (Whitelisting)**, the system provides a robust defense against phishing, malware, and defacement attacks.

---

## 🚀 Project Overview

In the modern digital landscape, malicious URLs are the primary entry point for cyber-attacks. This project moves beyond simple keyword matching by using **Lexical Forensic Analysis**. It evaluates the "DNA" of a URL—analyzing its length, character distribution, and structural anomalies to determine risk.

### 📸 App Preview
![Main Interface](screenshot1.png)

---

## ✨ Key Features

### 1. 🎯 Live Forensic Scanner
Analyze individual URLs instantly. The system provides:
- **Risk Gauge:** A visual representation of the threat probability.
- **Forensic Breakdown:** Specific reasons why a URL was flagged.
- **Reputation Check:** Automated bypass for verified domains like Google and GitHub.

### 2. 📂 Batch Analysis
Scan hundreds of URLs at once by uploading a CSV file.
- **Threat Distribution:** Visualizes results using interactive charts.
- **Exportable Reports:** Download analyzed data for security auditing.

---

## 🛠️ Technology Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | Streamlit |
| **Machine Learning** | Scikit-Learn (Random Forest) |
| **Data Handling** | Pandas & NumPy |
| **Visualization** | Plotly |
| **Domain Intelligence** | TLD-Extract |

---

## 🔍 How It Works

### 🧪 Feature Engineering
The model evaluates **8 structural features**:
1. **Length:** Detects abnormally long redirect links.
2. **Dot Count:** Identifies sub-domain spoofing.
3. **Special Characters:** Detection of symbols used in phishing scripts.
4. **IP Presence:** Flagging URLs that avoid DNS hostnames.

### 🤖 The ML Model
We utilize a **Random Forest Classifier**. This ensemble model uses 100 Decision Trees to "vote" on a URL's safety, ensuring high precision and reducing false alarms.

---

## 💻 How to Run the Project

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt

Train the Model:
code
Bash
python train_model.py
Launch the App:
code
Bash
streamlit run app.py
📊 Sample Visuals
![alt text](screenshot2.png)

Batch scan results showing threat distribution.
![alt text](screenshot3.png)

Real-time risk scoring for a suspicious link.