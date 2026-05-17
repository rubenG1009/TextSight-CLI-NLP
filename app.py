import streamlit as st
from textblob import TextBlob
import pandas as pd
import matplotlib.pyplot as plt

# --- Page Config ---
st.set_page_config(page_title="Insight-Pulse AI", page_icon="🧠", layout="wide")

# --- Logic Functions ---
def analyze_sentiment(text):
    analysis = TextBlob(text)
    # Polarity ranges from -1 (negative) to 1 (positive)
    if analysis.sentiment.polarity > 0:
        return "Positive", analysis.sentiment.polarity
    elif analysis.sentiment.polarity < 0:
        return "Negative", analysis.sentiment.polarity
    else:
        return "Neutral", analysis.sentiment.polarity

# --- UI Layout ---
st.title("🧠 Insight-Pulse AI: Sentiment Dashboard")
st.markdown("""
    This application analyzes the emotional tone of any text using Natural Language Processing (NLP).
    Perfect for analyzing customer reviews, news, or social media trends.
""")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 Input Data")
    user_input = st.text_area("Paste a news snippet or reviews here (one per line):", height=200)
    process_btn = st.button("Analyze Sentiment")

results = []

if process_btn and user_input:
    lines = user_input.split('\n')
    for line in lines:
        if line.strip():
            label, score = analyze_sentiment(line)
            results.append({"Text": line, "Sentiment": label, "Score": round(score, 2)})
    
    df = pd.DataFrame(results)

    with col2:
        st.subheader("📊 Analytics Results")
        st.dataframe(df, use_container_width=True)
        
        # Simple Chart
        if not df.empty:
            st.write("Distribution:")
            sentiment_counts = df['Sentiment'].value_counts()
            st.bar_chart(sentiment_counts)

    # Professional Summary
    st.divider()
    st.subheader("📈 Executive Summary")
    avg_score = df['Score'].mean()
    status = "Positive" if avg_score > 0 else "Negative" if avg_score < 0 else "Neutral"
    st.metric(label="Overall Sentiment Pulse", value=status, delta=f"{avg_score:.2f} score")

else:
    st.info("Waiting for input data to begin analysis...")

# --- Sidebar / Branding ---
st.sidebar.title("About Project")
st.sidebar.info("Developed as a showcase for AI/NLP integration in professional Python environments.")