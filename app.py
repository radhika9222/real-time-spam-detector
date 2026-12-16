import streamlit as st
import joblib

# 1. Load the trained AI brain
model = joblib.load("spam_detector_model.pkl")

# 2. Configure the web page
st.set_page_config(page_title="Real-Time Spam & Fake News Detector", page_icon="🛡️")
st.title("🛡️ Real-Time AI Spam & Fake News Detector")
st.write("Paste any SMS, WhatsApp forward, email, or headline below to verify it in real time.")

# 3. User text input box
user_input = st.text_area(
    "Enter message or headline:",
    height=120,
    placeholder="Type or paste a message here..."
)

# 4. Real-time prediction when user clicks button or types
if st.button("Analyze Message") or user_input.strip():
    if not user_input.strip():
        st.warning("Please enter some text first.")
    else:
        # Make prediction (0 = Real, 1 = Spam/Fake)
        prediction = model.predict([user_input])[0]
        # Get confidence probabilities
        probabilities = model.predict_proba([user_input])[0]

        spam_confidence = probabilities[1] * 100
        real_confidence = probabilities[0] * 100

        st.subheader("AI Analysis Result:")
        if prediction == 1:
            st.error(f"🚨 **SPAM / FAKE DETECTED** (Confidence: {spam_confidence:.1f}%)")
            st.write("⚠️ **Warning:** This message contains patterns commonly found in scams, spam, or fake forwards.")
        else:
            st.success(f"✅ **LOOKS REAL / SAFE** (Confidence: {real_confidence:.1f}%)")
            st.write("👍 This message appears to be normal, legitimate communication.")
