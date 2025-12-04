# API Usage Examples

## Using curl

### Check API is running
```bash
curl http://localhost:8000/
```

### Health check
```bash
curl http://localhost:8000/health
```

### Predict sentiment - Positive example
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d "{\"text\": \"I absolutely love this product! It exceeded all my expectations.\"}"
```

### Predict sentiment - Negative example
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d "{\"text\": \"Terrible quality. Completely disappointed with this purchase.\"}"
```

### Predict sentiment - Neutral example
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d "{\"text\": \"The product works as described. Nothing special.\"}"
```

## Using Python

### Simple example
```python
import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={"text": "This is amazing!"}
)

print(response.json())
# Output: {'text': 'This is amazing!', 'label': 'POSITIVE', 'score': 0.9998}
```

### Complete example with error handling
```python
import requests
from typing import Dict

def analyze_sentiment(text: str) -> Dict:
    """Analyze sentiment of text using the API"""
    try:
        response = requests.post(
            "http://localhost:8000/predict",
            json={"text": text},
            timeout=5
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        return {"error": "Cannot connect to API. Is it running?"}
    except requests.exceptions.Timeout:
        return {"error": "Request timed out"}
    except requests.exceptions.HTTPError as e:
        return {"error": f"HTTP error: {e}"}

# Test it
texts = [
    "I love this!",
    "This is terrible.",
    "It's okay, I guess."
]

for text in texts:
    result = analyze_sentiment(text)
    if "error" in result:
        print(f"Error: {result['error']}")
    else:
        print(f"Text: {result['text']}")
        print(f"Sentiment: {result['label']} (confidence: {result['score']:.2%})")
        print()
```

### Batch processing multiple texts
```python
import requests
from concurrent.futures import ThreadPoolExecutor

def analyze_text(text: str):
    response = requests.post(
        "http://localhost:8000/predict",
        json={"text": text}
    )
    return response.json()

# Multiple texts to analyze
texts = [
    "Great product, highly recommend!",
    "Waste of money, don't buy.",
    "Average quality, nothing special.",
    "Best purchase ever!",
    "Very disappointed.",
]

# Process in parallel
with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(analyze_text, texts))

# Print results
for result in results:
    print(f"{result['label']:8} ({result['score']:.4f}): {result['text']}")
```

## Using JavaScript/Node.js

### Using fetch (Node.js 18+)
```javascript
async function analyzeSentiment(text) {
    const response = await fetch('http://localhost:8000/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: text })
    });

    const data = await response.json();
    return data;
}

// Use it
analyzeSentiment("I love this product!")
    .then(result => {
        console.log(`Sentiment: ${result.label}`);
        console.log(`Confidence: ${result.score}`);
    })
    .catch(error => console.error('Error:', error));
```

### Using axios
```javascript
const axios = require('axios');

async function analyzeSentiment(text) {
    try {
        const response = await axios.post('http://localhost:8000/predict', {
            text: text
        });
        return response.data;
    } catch (error) {
        console.error('Error:', error.message);
        return null;
    }
}

// Example usage
const texts = [
    "This is fantastic!",
    "I hate this.",
    "It's okay."
];

async function analyzeAll() {
    for (const text of texts) {
        const result = await analyzeSentiment(text);
        if (result) {
            console.log(`${result.label}: ${text} (${result.score})`);
        }
    }
}

analyzeAll();
```

## Using PowerShell (Windows)

```powershell
# Health check
Invoke-RestMethod -Uri "http://localhost:8000/health" -Method Get

# Predict sentiment
$body = @{
    text = "This is an amazing product!"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://localhost:8000/predict" `
                              -Method Post `
                              -ContentType "application/json" `
                              -Body $body

Write-Host "Text: $($response.text)"
Write-Host "Label: $($response.label)"
Write-Host "Score: $($response.score)"
```

## Using httpie (if installed)

```bash
# Install httpie: pip install httpie

# Health check
http GET http://localhost:8000/health

# Predict sentiment
http POST http://localhost:8000/predict text="I love this!"
```

## Testing with Postman

1. Open Postman
2. Create a new POST request
3. URL: `http://localhost:8000/predict`
4. Headers: `Content-Type: application/json`
5. Body (raw JSON):
```json
{
  "text": "Your text here"
}
```
6. Click Send

## Response Format

All successful predictions return:
```json
{
  "text": "The input text",
  "label": "POSITIVE" or "NEGATIVE",
  "score": 0.0 to 1.0
}
```

## Error Responses

### Empty text (400 Bad Request)
```json
{
  "detail": "Text cannot be empty"
}
```

### Model not loaded (503 Service Unavailable)
```json
{
  "detail": "Model not loaded"
}
```

### Invalid JSON (422 Unprocessable Entity)
```json
{
  "detail": [
    {
      "loc": ["body", "text"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

## Real-world Use Cases

### 1. Analyze customer reviews
```python
import requests

reviews = [
    "The product arrived quickly and works great!",
    "Poor quality, broke after one week.",
    "Decent for the price, does what it says."
]

for review in reviews:
    result = requests.post(
        "http://localhost:8000/predict",
        json={"text": review}
    ).json()

    sentiment = "👍" if result['label'] == "POSITIVE" else "👎"
    print(f"{sentiment} {result['text']}")
```

### 2. Monitor social media mentions
```python
import requests
import time

def monitor_mentions(mentions):
    positive_count = 0
    negative_count = 0

    for mention in mentions:
        result = requests.post(
            "http://localhost:8000/predict",
            json={"text": mention}
        ).json()

        if result['label'] == "POSITIVE":
            positive_count += 1
        else:
            negative_count += 1

    total = len(mentions)
    print(f"Positive: {positive_count}/{total} ({positive_count/total:.1%})")
    print(f"Negative: {negative_count}/{total} ({negative_count/total:.1%})")

# Example usage
mentions = [
    "Just bought @Product and loving it!",
    "@Product customer service is terrible",
    "Best @Product I've ever used!"
]

monitor_mentions(mentions)
```

### 3. Filter feedback by sentiment
```python
import requests

def categorize_feedback(feedback_list):
    positive = []
    negative = []

    for feedback in feedback_list:
        result = requests.post(
            "http://localhost:8000/predict",
            json={"text": feedback}
        ).json()

        if result['label'] == "POSITIVE":
            positive.append(feedback)
        else:
            negative.append(feedback)

    return positive, negative

# Example
feedback = [
    "Great service, will recommend!",
    "Horrible experience, never again.",
    "Love the new features!",
    "App keeps crashing."
]

positive, negative = categorize_feedback(feedback)

print("POSITIVE FEEDBACK:")
for item in positive:
    print(f"  - {item}")

print("\nNEGATIVE FEEDBACK:")
for item in negative:
    print(f"  - {item}")
```
