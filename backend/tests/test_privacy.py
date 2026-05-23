import pytest
from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

class TestDataMinimization:
    def test_no_pii_in_crowd_snapshots(self):
        # We ensure ZoneDensity schema does not have PII
        from app.models.schemas import ZoneDensity
        fields = ZoneDensity.model_fields.keys()
        assert "user_id" not in fields
        assert "name" not in fields

    def test_operator_names_only_in_audit(self):
        from app.models.schemas import AgentActionLog
        fields = AgentActionLog.model_fields.keys()
        assert "user_id" in fields
        assert "ip_address" in fields

class TestGDPRCompliance:
    def test_data_export_requires_auth(self):
        response = client.get("/api/privacy/user-data/123")
        assert response.status_code in [401, 403]

class TestSecurityHeaders:
    def test_hsts_header_present(self):
        response = client.get("/health")
        assert response.headers.get("Strict-Transport-Security") == "max-age=31536000; includeSubDomains"

    def test_csp_header_present(self):
        response = client.get("/health")
        assert "default-src" in response.headers.get("Content-Security-Policy", "")

    def test_xframe_deny(self):
        response = client.get("/health")
        assert response.headers.get("X-Frame-Options") == "DENY"
