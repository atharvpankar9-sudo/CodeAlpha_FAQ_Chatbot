# CodeAlpha FAQ Chatbot

A small FAQ chatbot that uses Natural Language Processing (NLP) techniques to find the most similar stored question.

## Features
- Streamlit chat interface
- Sample FAQ knowledge base stored in JSON
- Text preprocessing and TF-IDF feature extraction
- Cosine similarity to select the closest FAQ
- Fallback response when no FAQ is similar enough

## Requirements
- Python 3.9 or newer

## Setup
```bash
python -m venv .venv
```
Windows:
```bash
.venv\Scripts\activate
```
macOS/Linux:
```bash
source .venv/bin/activate
```
Install and run:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## How it works
1. FAQ questions are loaded from `faqs.json`.
2. `TfidfVectorizer` converts the questions into numerical text vectors.
3. The user's question is converted using the same vectorizer.
4. Cosine similarity scores each FAQ and the highest-scoring answer is returned if it passes a threshold.

## Customize
Edit `faqs.json` to add your own questions and answers. Keep the same `question` and `answer` fields.

## Limitations
This is a retrieval-based FAQ chatbot, not a generative AI model. It can only answer from its FAQ knowledge base.

## Internship task
CodeAlpha AI Internship — Task 2: Chatbot for FAQs.
