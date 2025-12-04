# NLP Model Deployment with FastAPI

A minimal, self-contained deployment of a sentiment analysis NLP model using FastAPI.

## Project Overview

This project deploys a pre-trained sentiment analysis model (DistilBERT) as a REST API using FastAPI. The model automatically classifies text as POSITIVE or NEGATIVE with a confidence score.

## Project Structure

```
NLP-deploy/
├── app.py              # FastAPI application
├── test_api.py         # Test script for the API
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Requirements

- Python 3.8 or higher
- pip (Python package manager)

## Installation & Setup

### Step 1: Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI: Web framework for building APIs
- Uvicorn: ASGI server to run the application
- Transformers: Hugging Face library for NLP models
- PyTorch: Deep learning framework
- Pydantic: Data validation

**Note:** The first time you run the application, it will automatically download the DistilBERT sentiment analysis model (~250MB). This only happens once.

## Running the API

### Start the Server

```bash
python app.py
```

Or alternatively:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

The API will start on `http://localhost:8000`

You should see output like:
```
Loading sentiment analysis model...
Model loaded successfully!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## API Endpoints

### 1. Root Endpoint
**GET** `/`

Returns API information and available endpoints.

**Example:**
```bash
curl http://localhost:8000/
```

### 2. Health Check
**GET** `/health`

Check if the API and model are loaded and ready.

**Example:**
```bash
curl http://localhost:8000/health
```

### 3. Predict Sentiment
**POST** `/predict`

Analyze the sentiment of input text.

**Request Body:**
```json
{
  "text": "Your text here"
}
```

**Response:**
```json
{
  "text": "Your text here",
  "label": "POSITIVE",
  "score": 0.9998
}
```

**Example using curl:**
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{"text": "I love this product!"}'
```

**Example using Python requests:**
```python
import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={"text": "I love this product!"}
)
print(response.json())
```

### 4. Interactive Documentation
**GET** `/docs`

FastAPI automatically generates interactive API documentation (Swagger UI).

Open in browser: `http://localhost:8000/docs`

## Testing the API

Run the test script to verify all endpoints:

```bash
python test_api.py
```

This will test:
- Root endpoint
- Health check
- Multiple sentiment analysis examples

## Example Usage

### Positive Sentiment
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{"text": "This is amazing! Best product ever."}'
```

Response:
```json
{
  "text": "This is amazing! Best product ever.",
  "label": "POSITIVE",
  "score": 0.9999
}
```

### Negative Sentiment
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{"text": "Terrible experience. Very disappointed."}'
```

Response:
```json
{
  "text": "Terrible experience. Very disappointed.",
  "label": "NEGATIVE",
  "score": 0.9995
}
```

## Deployment Process Report

### Model Selection
- **Model:** distilbert-base-uncased-finetuned-sst-2-english
- **Task:** Binary sentiment analysis (Positive/Negative)
- **Source:** Hugging Face Transformers
- **Why:** Lightweight, fast, and accurate for sentiment analysis

### Framework Choice
- **FastAPI** was chosen over Flask because:
  - Built-in data validation with Pydantic
  - Automatic interactive API documentation
  - Async support for better performance
  - Modern Python features (type hints)
  - Better developer experience

### Architecture
1. **Model Loading:** Model is loaded once on application startup
2. **API Layer:** FastAPI handles HTTP requests/responses
3. **Validation:** Pydantic validates input data
4. **Inference:** Transformers pipeline processes text
5. **Response:** JSON response with label and confidence score

### Performance Characteristics
- **Startup Time:** 5-10 seconds (model loading)
- **Inference Time:** ~50-200ms per request (CPU)
- **Memory Usage:** ~1GB (model in memory)
- **Scalability:** Single instance, suitable for development/small-scale use

### Error Handling
- Empty text validation
- Model availability checks
- HTTP status codes (400, 503)
- Graceful error messages

## Limitations

- Single model for binary sentiment only
- CPU inference (GPU would be faster)
- No authentication/rate limiting
- Single process (not production-ready for high traffic)

## Future Enhancements

If scaling is needed:
- Add Docker containerization
- Use GPU for faster inference
- Add caching for common queries
- Implement batch prediction endpoint
- Add authentication (API keys/JWT)
- Deploy to cloud (AWS/GCP/Azure)
- Use NGINX/Gunicorn for production
- Add monitoring and logging

## Troubleshooting

### Port Already in Use
If port 8000 is busy, change the port in app.py:
```python
uvicorn.run("app:app", host="0.0.0.0", port=8080, reload=True)
```

### Model Download Issues
If the model fails to download, manually download it:
```python
from transformers import pipeline
pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
```

### Memory Issues
The model requires ~1GB RAM. If you have limited memory, consider using a smaller model or reducing the batch size.

## License

This project uses pre-trained models from Hugging Face, which are subject to their respective licenses.
