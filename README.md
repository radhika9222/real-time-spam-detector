# Real-Time AI Spam & Fake News Detector

A real-time Machine Learning web application built with Python, Scikit-Learn, and Streamlit that detects spam messages, scam links, and fake news forwards.

## How It Works
- **TF-IDF Vectorization:** Converts raw text into numerical word-importance scores.
- **Multinomial Naive Bayes:** Classifies text as Spam/Fake or Legitimate with confidence scores.
- **Streamlit UI:** Provides an interactive real-time web interface.

## How to Run Locally
1. Clone the repository:
   `git clone https://github.com`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Train the model:
   `python train_model.py`
4. Launch the web app:
   `streamlit run app.py`
