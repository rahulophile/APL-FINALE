import pytest
from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_auth_middleware_blocks_no_token():
    # Endpoints protected by require_role should reject unauthenticated requests
    response = client.get("/api/crowd/density")
    assert response.status_code in [401, 403]

def test_health_endpoint_public():
    # Health endpoint should be public
    response = client.get("/health")
    assert response.status_code == 200
