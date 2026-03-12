import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=API_KEY)

# Page title
st.title("🎭 AI Sentiment & Theme Analyzer")
st.write("Paste your customer reviews or any text and I'll analyze the sentiment and themes!")

# Text input
user_text = st.text_area("Paste your text here...", height=200,
                          placeholder="Paste customer reviews, survey responses, or any text...")

# Analyze button
if st.button("🔍 Analyze Sentiment & Themes"):
    if user_text:
        with st.spinner("AI is analyzing..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": """You are a sentiment analysis expert. 
                    Always start your response with a line in this exact format:
                    SENTIMENT_SCORE: [Positive/Negative/Neutral] | [0-100]%"""},
                    {"role": "user", "content": f"""Analyze the following text and provide:
                    1) Overall Sentiment (Positive/Negative/Neutral) with confidence %
                    2) Key Themes found in the text
                    3) Brief Summary
                    4) Actionable Recommendations
                    
                    Text: {user_text}"""}
                ]
            )

            result = response.choices[0].message.content

            # Extract sentiment score from first line
            lines = result.split('\n')
            first_line = lines[0]

            if "SENTIMENT_SCORE:" in first_line:
                parts = first_line.replace("SENTIMENT_SCORE:", "").strip().split("|")
                sentiment = parts[0].strip()
                score = int(parts[1].strip().replace("%", ""))

                # Show visual score
                col1, col2, col3 = st.columns(3)

                if sentiment == "Positive":
                    col1.success(f"😊 {sentiment}")
                elif sentiment == "Negative":
                    col1.error(f"😞 {sentiment}")
                else:
                    col1.warning(f"😐 {sentiment}")

                col2.metric("Confidence Score", f"{score}%")
                col3.progress(score/100)

                st.divider()

            # Show full analysis
            clean_result = '\n'.join(lines[1:]) if "SENTIMENT_SCORE:" in first_line else result
            st.markdown(clean_result)

    else:
        st.warning("⚠️ Please paste some text first!")