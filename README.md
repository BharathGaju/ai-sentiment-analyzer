# 🎭 AI Sentiment & Theme Analyzer

An intelligent web application that analyzes customer reviews, survey responses, or any text — detecting sentiment, extracting key themes, and generating actionable business recommendations using LLM APIs.

---

## 🌐 Live Demo
👉 [[Open Live App](https://bharathgaju-ai-sentiment-analyzer.streamlit.app)](https://ai-sentiment-analyzer-yvdznycxb7ckzr5h5sppyf.streamlit.app/)

---

## 📌 Overview

Understanding customer sentiment is critical for any business. This app takes raw unstructured text — customer reviews, survey responses, feedback forms — and automatically extracts meaningful insights that would otherwise take hours of manual analysis.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📝 Text Input | Paste any text — reviews, surveys, feedback |
| 😊 Sentiment Detection | Positive / Negative / Neutral classification |
| 📊 Confidence Score | Percentage confidence with visual progress bar |
| 🏷️ Key Theme Extraction | Identifies main topics discussed in the text |
| 📋 Brief Summary | Concise summary of the overall feedback |
| 💡 Actionable Recommendations | Business recommendations based on the analysis |

---

## 🛠️ Tech Stack

- **Python 3.x**
- **Streamlit** — Web application framework
- **Groq API (LLaMA 3.3)** — Sentiment analysis and theme extraction
- **python-dotenv** — Environment variable management

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/BharathGaju/ai-sentiment-analyzer.git
cd ai-sentiment-analyzer
```

### 2. Install dependencies
```bash
pip install streamlit groq python-dotenv
```

### 3. Set up API key
Create a `.env` file in the root folder:
```
GROQ_API_KEY=your-groq-api-key-here
```
Get your free API key at: https://console.groq.com/

### 4. Run the app
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 📂 Project Structure

```
ai-sentiment-analyzer/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env                # API key (not committed to GitHub)
├── .gitignore          # Git ignore file
└── README.md           # Project documentation
```

---

## 💡 How It Works

```
User pastes text (reviews/feedback)
      ↓
Text sent to Groq LLM API
      ↓
AI analyzes sentiment and extracts themes
      ↓
Confidence score calculated
      ↓
App displays results with visual indicators
      ↓
Actionable recommendations generated
```

---

## 📊 Sample Output

**Input:** Customer reviews mentioning product quality, fast delivery, and slow support

**Output:**
- 😊 **Sentiment:** Positive (80%)
- **Key Themes:** Product quality, Delivery speed, Customer service, Pricing
- **Summary:** Customer satisfied with product and delivery but frustrated with support response time
- **Recommendations:** Improve customer service SLA, maintain product quality standards

---

## 🎯 Use Cases

- **E-Commerce** — Analyze product reviews at scale
- **CRM Teams** — Understand customer feedback trends
- **Marketing** — Gauge campaign reception
- **Product Teams** — Identify pain points from user feedback
- **HR Teams** — Analyze employee survey responses

---

## 📦 Requirements

```
streamlit
groq
python-dotenv
```

---

## 👨‍💻 Author

**Bharath KG** — Data Analyst  
📧 bharath4637@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/bharath-k-g-2971a5bb)  
🐙 [GitHub](https://github.com/BharathGaju)

---

## ⭐ If you found this useful, please give it a star!
