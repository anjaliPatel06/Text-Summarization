# BART Text Summarizer

This project uses a fine-tuned BART transformer for abstractive text summarization.

## Tech Stack
- Python
- Hugging Face Transformers
- FastAPI
- HTML/CSS/JavaScript

## Model
The fine-tuned model is hosted on Hugging Face Hub:
https://huggingface.co/PatelAnjali/bart-text-summarizer

## How to Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
