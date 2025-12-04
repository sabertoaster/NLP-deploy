from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline
import uvicorn

app = FastAPI(title="NLP Sentiment Analysis API", version="1.0.0")

# Load pre-trained sentiment analysis model (distilbert-base-uncased-finetuned-sst-2-english)
# This model will be downloaded automatically on first run
sentiment_analyzer = None

@app.on_event("startup")
async def load_model():
    """Load the sentiment analysis model on startup"""
    global sentiment_analyzer
    print("Loading sentiment analysis model...")
    sentiment_analyzer = pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
    )
    print("Model loaded successfully!")

class TextInput(BaseModel):
    text: str

class SentimentResponse(BaseModel):
    text: str
    label: str
    score: float

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "NLP Sentiment Analysis API",
        "endpoints": {
            "/": "API information",
            "/health": "Health check",
            "/predict": "POST - Analyze sentiment of text",
            "/docs": "Interactive API documentation"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    if sentiment_analyzer is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    return {"status": "healthy", "model": "loaded"}

@app.post("/predict", response_model=SentimentResponse)
async def predict_sentiment(input_data: TextInput):
    """
    Analyze the sentiment of input text

    Returns:
    - label: POSITIVE or NEGATIVE
    - score: Confidence score (0-1)
    """
    if sentiment_analyzer is None:
        raise HTTPException(status_code=503, detail="Model not loaded")

    if not input_data.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    # Get prediction
    result = sentiment_analyzer(input_data.text)[0]

    return SentimentResponse(
        text=input_data.text,
        label=result["label"],
        score=round(result["score"], 4)
    )

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
