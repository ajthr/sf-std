
import pytest
from sf_std.api.auth import SalesforceAuth

def test_auth_login_success(requests_mock, mock_auth_response):
    instance_url = "https://test.salesforce.com"
    requests_mock.post(
        f"{instance_url}/services/oauth2/token",
        json=mock_auth_response,
        status_code=200
    )
    
    auth = SalesforceAuth(instance_url, "client_id", "client_secret")
    
    assert auth.access_token == "test_token"
    assert auth.instance_url == "https://test.salesforce.com"

def test_auth_login_failure(requests_mock):
    instance_url = "https://test.salesforce.com"
    requests_mock.post(
        f"{instance_url}/services/oauth2/token",
        status_code=400,
        json={"error": "invalid_grant"}
    )
    
    auth = SalesforceAuth(instance_url, "client_id", "client_secret")
    assert auth.access_token is None
