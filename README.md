# 💰 Personal Finance Chatbot

A modern Streamlit app that analyzes expenses and provides **AI-generated budget summaries** and **chat-based financial advice** — powered by **Google Gemini AI** (free tier).

## Features

- 📊 Interactive expense breakdown with Plotly donut charts
- 🤖 AI-powered financial advice via Gemini 2.0 Flash
- 📁 CSV upload or manual expense entry
- 🌙 Premium dark-themed glassmorphism UI

## How to run locally

1. Clone repo
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`
5. Get a **free** Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)
6. Create a `.env` file with `GEMINI_API_KEY=your_key_here`
7. Run: `streamlit run app.py`
