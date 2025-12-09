
from fastapi.testclient import TestClient
from main import app


client = TestClient(app)

def test_transform_tokens_lowercase():
    payload = {"text": "Hello world"}
    response = client.post("/transformation", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["tokens"] == ["hello", "world"]
    assert data["count"] == 2
    assert data["has_numbers"] == False

def test_transform_tokens_lowercase_and_has_number():
    payload = {"text": "Api v2.0 is live!"}
    response = client.post("/transformation", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["tokens"] == ["api", "v2.0", "is", "live!"]
    assert data["count"] == 4
    assert data["has_numbers"] == True

def test_transform_no_token():
    payload = {"text": ""}
    response = client.post("/transformation", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["tokens"] == []
    assert data["count"] == 0
    assert data["has_numbers"] == False

def test_transform_missing_text():
    payload = {}
    response = client.post("/transformation", json=payload)

    assert response.status_code in (400, 422)
    data = response.json()
    assert data["error"] == "The 'text' field is required in the request body."

def test_transform_text_is_number_value():
    payload = {"text": 1}
    response = client.post("/transformation", json=payload)

    assert response.status_code in (400, 422)
    data = response.json()
    assert data["error"] == "Value error, Text must be a string."

def test_transform_text_is_None():
    payload = {"text": None}
    response = client.post("/transformation", json=payload)

    assert response.status_code in (400, 422)
    data = response.json()
    assert data["error"] == "Value error, Text must be a string."