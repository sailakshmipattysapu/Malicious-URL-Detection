#  SafeLink : Advanced Malicious URL Detector

**SafeLink** is a professional-grade cybersecurity tool designed to detect and analyze malicious URLs in real-time. By combining **Machine Learning (Random Forest)** with a **Global Reputation Engine (Whitelisting)**, the system provides a robust defense against phishing, malware, and defacement attacks.

---

##  Project Overview

In the modern digital landscape, malicious URLs are the primary entry point for cyber-attacks. This project moves beyond simple keyword matching by using **Lexical Forensic Analysis**. It evaluates the "DNA" of a URL—analyzing its length, character distribution, and structural anomalies to determine risk.

###  App Preview
![Main Interface](screenshot1.png)
*(Replace 'screenshot1.png' with your actual screenshot filename)*

---

##  Key Features

### 1.  Live Forensic Scanner
Analyze individual URLs instantly. The system provides:
- **Risk Gauge:** A visual representation of the threat probability.
- **Forensic Breakdown:** Specific reasons why a URL was flagged (e.g., IP usage, excessive sub-domains).
- **Reputation Check:** Automated bypass for verified domains like Google, GitHub, and Kaggle.

### 2.  Batch Analysis
Scan hundreds of URLs at once by uploading a CSV file.
- **Threat Distribution:** Visualizes the results using interactive Pie Charts.
- **Exportable Reports:** Download the analyzed data for further security auditing.

### 3.  Hybrid Intelligence
- **Machine Learning:** A Random Forest Classifier trained on 100,000+ samples.
- **Lexical Engineering:** Extracts 8 mathematical features from URL strings.

---

##  Technology Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | Streamlit |
| **Machine Learning** | Scikit-Learn (Random Forest) |
| **Data Handling** | Pandas & NumPy |
| **Visualization** | Plotly & Matplotlib |
| **Domain Intelligence** | TLD-Extract |

---

##  How It Works (Code Explanation)

###  Feature Engineering
The model doesn't just read the URL; it looks at **8 structural features**:
1. **Length:** Malicious links are often abnormally long.
2. **Dot Count:** Multiple dots often indicate sub-domain spoofing.
3. **Special Characters:** Detection of `@`, `?`, `&` used in phishing scripts.
4. **IP Presence:** Flagging URLs that use raw IP addresses instead of hostnames.
5. **Entropy:** Analyzing the randomness of characters in the URL.

###  The ML Model
We utilize a **Random Forest Classifier**. This model is an ensemble of 100 Decision Trees that "vote" on whether a URL is safe or malicious. This provides high accuracy and prevents the model from being tricked by small variations in attack patterns.

---

##  How to Run the Project

Follow these steps to get the project running on your local machine:

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/Malicious-URL-Detection.git
cd Malicious-URL-Detection


### 2. Install Dependencies
Make sure you have Python installed, then run:
```bash
pip install -r requirements.txt
### 3. Train the Model
Run the training script to generate the url_model.pkl file:
```bash
python train_model.py
### 4. Launch the App
Start the Streamlit dashboard:
```bash
streamlit run app.py
### Sample Visuals
![alt text](screenshot2.png)

Figure 1: Batch scan results showing threat distribution.
![alt text](screenshot3.png)

Figure 2: Real-time risk scoring for a suspicious link.
### Dataset Source
The model is trained on the University of New Brunswick (UNB) Malicious URL Dataset, which includes:
Benign: Safe, everyday links.
Phishing: Sites designed to steal user data.
Malware: Sites hosting malicious payloads.
Defacement: Hacked websites with changed content.

Developed for Cybersecurity Research Purposes.
 Stay Safe Online!