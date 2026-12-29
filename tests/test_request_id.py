from fastapi.testclient import TestClient
from unittest.mock import Mock, patch
from app.main import app


class TestAnalyzeRequestId:
    @patch('app.main.model_manager.get_model')
    def test_body_request_id_matches_response_header(self, mock_get_model):
        """Test that the request_id in the body is the one sent as X-Request-ID."""
        mock_get_model.return_value = Mock(
            return_value=[{"label": "POSITIVE", "score": 0.9999}]
        )

        response = TestClient(app).post(
            "/api/v1/analyze",
            json={"text": "I love this product!"}
        )

        assert response.status_code == 200
        assert response.json()["request_id"] == response.headers["X-Request-ID"]
