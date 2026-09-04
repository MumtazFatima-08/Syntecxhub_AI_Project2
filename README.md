# Syntecxhub Sentiment AI Dashboard 📊

A lightweight sentiment analysis dashboard built with Python and Streamlit. The application analyzes text reviews or client feedback and classifies sentiment using a custom keyword-weighted scoring approach.

## Overview

The project focuses on the fundamentals of text preprocessing, sentiment scoring, modular Python design, and presenting analysis results through an interactive web interface.

### Features

- Positive and negative sentiment classification
- Keyword-weighted sentiment scoring
- Text preprocessing and normalization
- Interactive Streamlit dashboard
- Modular Python implementation
- Simple, readable sentiment analysis pipeline

## How It Works

```text
User Input
    ↓
Text Preprocessing
    ↓
Keyword / Sentiment Matching
    ↓
Weighted Sentiment Score
    ↓
Sentiment Classification
    ↓
Dashboard Result
```

The system processes the input text, checks for sentiment-related terms, applies their configured weights, and uses the resulting score to determine the sentiment.

## Project Architecture

The code is divided into separate modules so that the interface, preprocessing, sentiment vocabulary, and classification logic remain independent.

```text
Syntecxhub_AI_Project2/
│
├── app.py
├── config.py
├── data_processor.py
├── lexicon.py
├── model_engine.py
├── requirements.txt
└── README.md
```

### Module Responsibilities

- **`app.py`** — Streamlit interface and application entry point.
- **`config.py`** — Configuration and application constants.
- **`data_processor.py`** — Text cleaning and normalization.
- **`lexicon.py`** — Positive and negative sentiment terms with their weights.
- **`model_engine.py`** — Sentiment scoring and classification logic.

## Tech Stack

- **Python**
- **Streamlit**
- **Pandas**
- **Natural Language Processing concepts**

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/MumtazFatima-08/Syntecxhub_AI_Project2.git
cd Syntecxhub_AI_Project2
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the dashboard

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## Example

**Input:**

```text
I really enjoyed this product. It was simple and useful.
```

**Result:**

```text
Positive sentiment
```

## Model Performance

The repository currently reports the following baseline evaluation results:

- **Accuracy:** 94.2%
- **F1-Score:** 0.938

These metrics should be interpreted in the context of the dataset and evaluation procedure used by the project.

## Limitations

Because the current approach relies on keyword-weighted sentiment scoring, it may have difficulty with:

- Sarcasm and irony
- Context-dependent language
- Negation
- Slang and ambiguous expressions
- Sentences where sentiment depends heavily on surrounding context

## Future Improvements

- Context-aware sentiment models
- Transformer-based NLP models
- Improved handling of negation and sarcasm
- Larger and more diverse datasets
- Comparison of multiple sentiment analysis approaches
- More detailed evaluation and error analysis

## Author

**Mumtaz Fatima**

CSE (AI & ML) Student
