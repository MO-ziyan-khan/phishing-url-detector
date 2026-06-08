import streamlit as st
import joblib
import pandas as pd
from model import extract_features

model = joblib.load('phishing_model.pkl')

st.set_page_config(page_title="Phishing URL Detector", page_icon="🔐")
st.title("🔐 Phishing URL Detector")
st.write("Enter a URL to check if it's **Safe** or **Phishing**")

url_input = st.text_input("Enter URL", placeholder="https://example.com")

if st.button("Check URL"):
    if url_input.strip() == "":
        st.warning("Please enter a URL!")
    else:
        features = extract_features(url_input)
        features_df = pd.DataFrame([features])
        prediction = model.predict(features_df)[0]
        probability = model.predict_proba(features_df)[0]

        if prediction == 1:
            st.error("🚨 PHISHING URL DETECTED!")
            st.write(f"Confidence: **{probability[1]*100:.1f}%**")
        else:
            st.success("✅ This URL appears SAFE")
            st.write(f"Confidence: **{probability[0]*100:.1f}%**")

        with st.expander("See extracted features"):
            st.dataframe(features_df.T.rename(columns={0: 'Value'}))
