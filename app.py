import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("🔍 Phishing URL Detection App")

st.markdown("Enter the following feature values to check if a URL is **phishing or legitimate**:")

# Example input fields (adjust names to match your dataset features)
PrefixSuffix = st.number_input("PrefixSuffix-", min_value=-1, max_value=1, step=1)
SubDomains = st.number_input("SubDomains", min_value=-1, max_value=1, step=1)
HTTPS = st.number_input("HTTPS", min_value=-1, max_value=1, step=1)
AnchorURL = st.number_input("AnchorURL", min_value=-1, max_value=1, step=1)
WebsiteTraffic = st.number_input("WebsiteTraffic", min_value=-1, max_value=1, step=1)

# Convert to DataFrame (order of columns must match training data)
features = pd.DataFrame([[PrefixSuffix, SubDomains, HTTPS, AnchorURL, WebsiteTraffic]],
                        columns=["PrefixSuffix-", "SubDomains", "HTTPS", "AnchorURL", "WebsiteTraffic"])

if st.button("Predict"):
    prediction = model.predict(features)[0]
    if prediction == 1:
        st.success("✅ Legitimate Website")
    else:
        st.error("🚨 Phishing Website Detected!")
