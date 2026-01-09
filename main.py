from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from transformers import BartTokenizer,BartForConditionalGeneration
import torch
from transformers import GenerationConfig
from transformers import pipeline

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_NAME = "PatelAnjali/bart-text-summarizer"

tokenizer = BartTokenizer.from_pretrained(MODEL_NAME)
model = BartForConditionalGeneration.from_pretrained(MODEL_NAME)

summarizer = pipeline(
    "summarization",
    model=MODEL_NAME,
    tokenizer=MODEL_NAME
)

class TextInput(BaseModel):
    text: str

@app.post('/summarize')
def summarize(data:TextInput):
    inputs = summarizer(
        data.text,
        max_length=70,
        min_length=25,
        do_sample=False,
        no_repeat_ngram_size=3,
        repetition_penalty=2.0,
        truncation=True

    )

    return {"summary" : inputs[0]['summary_text']}

app.mount(
    "/",
     StaticFiles(directory="frontend", html=True),
     name="frontend"
)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)