import streamlit as st
import joblib
import pandas as pd
import numpy as np
import re
import tldextract
import plotly.graph_objects as go
import plotly.express as px

# --- CONFIGURATION & ASSETS ---
st.set_page_config(page_title="SafeLink ", layout="wide", page_icon="")

# Custom CSS for a professional look
st.markdown("""
    <style>
    .stMetric { background-color: #ffffff; padding: 10px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    [data-testid="stExpander"] { border: 1px solid #e6e9ef; border-radius: 8px; }
    </style>
    """, unsafe_allow_html=True)

# Feature extraction (Must match the training code)
def extract_features(url):
    url = str(url)
    return [
        len(url), url.count('.'), url.count('-'), url.count('@'),
        1 if 'https' in url else 0, len(re.findall(r'[?&=%]', url)),
        1 if re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', url) else 0,
        url.count('www')
    ]

@st.cache_resource
def load_model():
    # Ensure url_model.pkl exists in your folder
    return joblib.load('url_model.pkl')

model = load_model()

# Global Reputation Database (Whitelist)
WHITELIST = {
    'google.com': 'Global Search Engine & Verified Infrastructure',
    'github.com': 'Trusted Software Development Platform',
    'wikipedia.org': 'Verified Educational Resource',
    'microsoft.com': 'Verified Technology Provider',
    'linkedin.com': 'Verified Professional Network',
    'youtube.com': 'Verified Media Platform',
    'kaggle.com': 'Verified Data Science Community',
    'streamlit.io': 'Verified Application Framework'
}

# --- UI COMPONENTS ---
def plot_gauge(score):
    fig = go.Figure(go.Indicator(
        mode = "gauge+number", value = score,
        gauge = {'axis': {'range': [0, 100]},
                 'bar': {'color': "#34495e"},
                 'steps': [{'range': [0, 40], 'color': "#2ecc71"},
                           {'range': [40, 70], 'color': "#f1c40f"},
                           {'range': [70, 100], 'color': "#e74c3c"}]}))
    fig.update_layout(height=250, margin=dict(l=10, r=10, t=40, b=10))
    return fig

# --- MAIN APP UI ---
st.title(" SafeLink : Advanced URL Scanner")
st.markdown("A real-time cybersecurity tool using Hybrid  and Reputation Analysis.")

# Define only 2 Tabs
tab1, tab2 = st.tabs([" Live Scanner", " Batch Analysis"])

# --- TAB 1: LIVE SCANNER ---
with tab1:
    col1, col2 = st.columns([2, 1])
    with col1:
        url_input = st.text_input("Enter URL for forensic analysis:", placeholder="https://example.com")
        scan_btn = st.button(" Run Security Audit")
    
    if scan_btn and url_input:
        domain = tldextract.extract(url_input).registered_domain
        
        # Check Whitelist
        if domain in WHITELIST:
            st.success(f"### Result: VERIFIED SAFE")
            with st.expander(" Reputation Analysis", expanded=True):
                st.write(f"**Domain:** `{domain}`")
                st.write(f"**Status:** White-listed")
                st.write(f"**Description:** {WHITELIST[domain]}. This entity is a verified global provider with a clean security record.")
        else:
            # Run AI Model
            feats = np.array(extract_features(url_input)).reshape(1, -1)
            prediction = model.predict(feats)[0]
            prob = model.predict_proba(feats)
            risk_score = max(prob[0]) * 100

            with col2:
                st.plotly_chart(plot_gauge(risk_score), use_container_width=True)

            if prediction == 'benign':
                st.success(f"### Result: PROBABLY SAFE")
                with st.expander(" Security Reasoning"):
                    st.write("Our AI analyzed the URL structure and found **no structural anomalies** common in phishing or malware delivery.")
            else:
                st.error(f"### Threat Detected: {prediction.upper()}")
                with st.expander(" Forensic Anomalies", expanded=True):
                    st.write(f"**Risk Confidence:** {risk_score:.1f}%")
                    st.write("**Identified Red Flags:**")
                    if len(url_input) > 75: st.write("- Unusual URL length (Often used to hide redirects)")
                    if url_input.count('.') > 3: st.write("- High sub-domain count (Potential domain-squatting)")
                    if '@' in url_input: st.write("- Use of '@' symbol (Commonly used for URL spoofing)")
                    if re.search(r'\d{1,3}\.', url_input): st.write("- Direct IP address usage (Avoids DNS reputation checks)")

# --- TAB 2: BATCH ANALYSIS ---
with tab2:
    st.subheader("Bulk Threat Inspection")
    uploaded_file = st.file_uploader("Upload CSV (must contain a 'url' column)", type="csv")
    
    if uploaded_file:
        df_bulk = pd.read_csv(uploaded_file)
        if 'url' in df_bulk.columns:
            results = []
            for u in df_bulk['url']:
                domain = tldextract.extract(str(u)).registered_domain
                if domain in WHITELIST:
                    results.append("Verified Safe")
                else:
                    feats = np.array(extract_features(u)).reshape(1, -1)
                    results.append(model.predict(feats)[0])
            
            df_bulk['Security_Status'] = results
            
            c1, c2 = st.columns([1, 2])
            with c1:
                st.write("**Scan Summary:**")
                st.write(df_bulk['Security_Status'].value_counts())
            with c2:
                fig_pie = px.pie(df_bulk, names='Security_Status', hole=0.4, 
                                 title="Threat Distribution", 
                                 color_discrete_sequence=px.colors.qualitative.Safe)
                st.plotly_chart(fig_pie, use_container_width=True)
            
            st.dataframe(df_bulk, use_container_width=True)
            
            # Export Option
            csv = df_bulk.to_csv(index=False).encode('utf-8')
            st.download_button(" Download Report", csv, "scan_results.csv", "text/csv")
        else:
            st.error("The uploaded CSV is missing the required 'url' column.")