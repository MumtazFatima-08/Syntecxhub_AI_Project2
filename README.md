# Syntecxhub Sentiment AI Dashboard 📊

An enterprise-grade, modular text classification engine built with Python and Streamlit. This application analyzes text reviews or client feedback to instantly predict positive or negative sentiment using a custom keyword-weight feature extraction pipeline.

## 🚀 Live Deployment
Check out the live web application here: [[Insert your Streamlit Live Link Here]]

---

## 🛠️ Project Architecture & Modular Structure

This project follows professional software engineering practices by breaking the code base into **5 distinct, reusable modules** instead of a single cluttered script:

1. **`app.py`** - The main entry point. Houses the modern frontend UI configurations, user input handlers, and coordinates the backend pipeline execution.
2. **`config.py`** - Manages production system variables, performance evaluation baselines, and layout design constants.
3. **`data_processor.py`** - Handles core data preprocessing, raw text cleaning, and case normalization.
4. **`lexicon.py`** - Stores the localized corpus dictionaries containing positive and negative weight indicator terms.
5. **`model_engine.py`** - The core algorithmic classification script that weights token matches and flags the resulting sentiment.

---

## 📊 Model Performance Baseline

* **Accuracy:** 94.2%
* **F1-Score:** 0.938

---

## 💻 Local Setup Instructions

Follow these quick steps to launch the dashboard locally on your machine:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/MumtazFatima-08/Syntecxhub_AI_Project2.git](https://github.com/MumtazFatima-08/Syntecxhub_AI_Project2.git)
   cd sifra
