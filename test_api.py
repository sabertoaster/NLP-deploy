import requests
import json

# Base URL of the API
BASE_URL = "http://localhost:8000"

def test_root():
    """Test root endpoint"""
    print("\n=== Testing Root Endpoint ===")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_health():
    """Test health check endpoint"""
    print("\n=== Testing Health Check ===")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_sentiment(text):
    """Test sentiment analysis endpoint"""
    print(f"\n=== Testing Sentiment Analysis ===")
    print(f"Input Text: '{text}'")

    response = requests.post(
        f"{BASE_URL}/predict",
        json={"text": text}
    )

    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

if __name__ == "__main__":
    print("Starting API Tests...")
    print("Make sure the API is running on http://localhost:8000")

    try:
        # Test root endpoint
        test_root()

        # Test health check
        test_health()

        # Test sentiment analysis with various examples
        test_cases = [
            "I love this product! It's amazing and works perfectly.",
            "This is terrible. Worst experience ever.",
            "The movie was okay, nothing special.",
            "Absolutely fantastic! Best decision I ever made.",
            "I'm disappointed with the quality."
        ]

        for text in test_cases:
            test_sentiment(text)

        print("\n=== All Tests Completed ===")

    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect to API. Make sure it's running on http://localhost:8000")
    except Exception as e:
        print(f"\nError: {e}")
