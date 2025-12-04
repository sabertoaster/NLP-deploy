# Quick Start Guide

Get your NLP sentiment analysis API running in 3 steps!

## Prerequisites

- Python 3.8 or higher installed
- pip (Python package manager)
- Internet connection (for first-time model download)

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This will take 1-2 minutes and install all required packages.

## Step 2: Start the Server

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
./run.sh
```

**Or manually:**
```bash
python app.py
```

Wait 5-10 seconds for the model to load. You'll see:
```
Loading sentiment analysis model...
Model loaded successfully!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## Step 3: Test It!

**Option A: Run the test script**
```bash
python test_api.py
```

**Option B: Use curl**
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d "{\"text\": \"I love this!\"}"
```

**Option C: Open your browser**

Go to: http://localhost:8000/docs

This opens the interactive API documentation where you can test the API directly!

## Expected Output

```json
{
  "text": "I love this!",
  "label": "POSITIVE",
  "score": 0.9998
}
```

## What's Next?

- Read **README.md** for detailed documentation
- Check **examples.md** for code examples in Python, JavaScript, curl, etc.
- Review **DEPLOYMENT_REPORT.md** for technical details

## Troubleshooting

### "Python not found"
Install Python from https://python.org

### "Port 8000 already in use"
Change the port in app.py line 78:
```python
uvicorn.run("app:app", host="0.0.0.0", port=8080, reload=True)
```

### "Model download fails"
Check your internet connection. The model is ~250MB and downloads automatically on first run.

### "Module not found"
Run: `pip install -r requirements.txt`

## File Overview

- **app.py** - Main API application
- **test_api.py** - Automated tests
- **requirements.txt** - Python dependencies
- **README.md** - Full documentation
- **DEPLOYMENT_REPORT.md** - Technical report
- **examples.md** - Code examples
- **run.bat / run.sh** - Launch scripts

## API Endpoints

- `GET /` - API info
- `GET /health` - Health check
- `POST /predict` - Analyze sentiment
- `GET /docs` - Interactive documentation

## Example API Call (Python)

```python
import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={"text": "This is amazing!"}
)

result = response.json()
print(f"Sentiment: {result['label']}")
print(f"Confidence: {result['score']}")
```

## Stop the Server

Press `Ctrl+C` in the terminal where the server is running.

---

**That's it! You now have a working NLP API!** 🚀
