import pytest
from app.main import app, calculate_discount

def test_calculate_discount():
    assert calculate_discount(100, 20) == 80.0
    assert calculate_discount(50, 0) == 50.0

def test_invalid_discount():
    with pytest.raises(ValueError):
        calculate_discount(100, 150)

def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "UP"}