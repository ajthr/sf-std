
import pytest
from sf_std.client import Salesforce

def test_client_request_success(mock_salesforce, requests_mock):
    # Auth is already mocked in fixture
    client = mock_salesforce
    
    requests_mock.get(
        "https://test.salesforce.com/services/data/v61.0/sobjects/Account/123",
        json={"Id": "123", "Name": "Test Account"},
        status_code=200,
        headers={"Content-Type": "application/json"}
    )
    
    # We test _request implicitly via headers or direct call
    response = client._request("GET", "https://test.salesforce.com/services/data/v61.0/sobjects/Account/123")
    assert response["Id"] == "123"
    assert requests_mock.last_request.headers["Authorization"] == "Bearer test_token"

def test_client_token_refresh(mock_salesforce, requests_mock, mock_auth_response):
    client = mock_salesforce
    
    # First request fails with 401
    requests_mock.get(
        "https://test.salesforce.com/some-endpoint",
        [
            {"status_code": 401, "json": {"error": "Session expired"}},
            {"status_code": 200, "json": {"success": True}}
        ]
    )
    
    # Mock the re-login call
    requests_mock.post(
        "https://test.salesforce.com/services/oauth2/token",
        json=mock_auth_response
    )
    
    response = client._request("GET", "https://test.salesforce.com/some-endpoint")
    assert response["success"] is True
    # Verify login was called again (total 2 times: 1 in init, 1 in refresh)
    assert len([x for x in requests_mock.request_history if "oauth2/token" in x.url]) >= 2
