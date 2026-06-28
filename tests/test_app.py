"""
Basic test suite for the Insurance Premium Prediction API.
Run with: pytest tests/
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

VALID_PAYLOAD = {
    "age": 30,
    "weight": 65.0,
    "height": 1.7,
    "income_lpa": 12.0,
    "smoker": False,
    "city": "Mumbai",
    "occupation": "private_job"
}


def test_home():
    resp = client.get("/")
    assert resp.status_code == 200
    assert "message" in resp.json()


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "ok"
    assert body["MODEL_loaded"] is True


def test_predict_valid_input():
    resp = client.post("/predict", json=VALID_PAYLOAD)
    assert resp.status_code == 200
    body = resp.json()
    assert "predicted_category" in body
    assert body["predicted_category"] in ["Low", "Medium", "High"]
    assert 0 <= body["confidence"] <= 1


def test_predict_invalid_age():
    payload = VALID_PAYLOAD.copy()
    payload["age"] = -5
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 422  # pydantic validation error


def test_predict_invalid_occupation():
    payload = VALID_PAYLOAD.copy()
    payload["occupation"] = "astronaut"  # not in allowed Literal values
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 422


def test_predict_invalid_weight_too_high():
    payload = VALID_PAYLOAD.copy()
    payload["weight"] = 1000  # unrealistic, should fail validation
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 422


def test_city_tier_normalization():
    payload = VALID_PAYLOAD.copy()
    payload["city"] = "mumbai"  # lowercase, should still resolve to tier 1
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 200
