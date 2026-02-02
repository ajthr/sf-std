
import pytest
from sf_std.client import Salesforce

@pytest.fixture
def mock_salesforce(requests_mock, mock_auth_response):
    requests_mock.post("https://test.salesforce.com/services/oauth2/token", json=mock_auth_response)
    return Salesforce("https://test.salesforce.com", "client_id", "client_secret")

@pytest.fixture
def mock_auth_response():
    return {
        "access_token": "test_token",
        "instance_url": "https://test.salesforce.com",
        "id": "https://test.salesforce.com/id/00Dxx0000001gEH/005xx000001Sv6AAAS",
        "token_type": "Bearer",
        "issued_at": "1234567890",
        "signature": "test_signature"
    }
