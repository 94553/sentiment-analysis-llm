from fastapi import FastAPI
import requests
from typing import List

app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/generate"

def analyze_sentiment(text: str) -> str:
    prompt = f"""
    Classify the sentiment of the following text into one of three categories: Positive, Negative, or Neutral.
    Text: "{text}"
    Answer with only one word: Positive, Negative, or Neutral.
    """

    payload = {
        "model": "llama3.1",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    if response.status_code == 200:
        result = response.json()
        sentiment = result["response"].strip()
        return sentiment
    else:
        return "Error"

@app.post("/analyze-sentiments")
def get_sentiments(input: dict):
    texts: List[str] = input.get("texts", [])
    results = []
    for text in texts:
        sentiment = analyze_sentiment(text)
        results.append({"text": text, "sentiment": sentiment})
    return {"results": results}
