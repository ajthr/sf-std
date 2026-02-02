
import pytest

def test_sobjects_get(mock_salesforce, requests_mock):
    requests_mock.get(
        "https://test.salesforce.com/services/data/v61.0/sobjects/Account/123",
        json={"Id": "123", "Name": "Test Account"},
        status_code=200
    )
    
    res = mock_salesforce.sobjects.get("Account", "123")
    assert res["Name"] == "Test Account"

def test_sobjects_create(mock_salesforce, requests_mock):
    requests_mock.post(
        "https://test.salesforce.com/services/data/v61.0/sobjects/Account",
        json={"id": "123", "success": True},
        status_code=201
    )
    
    res = mock_salesforce.sobjects.create("Account", {"Name": "New Account"})
    assert res["success"] is True
    assert requests_mock.last_request.json() == {"Name": "New Account"}

def test_sobjects_update(mock_salesforce, requests_mock):
    requests_mock.patch(
        "https://test.salesforce.com/services/data/v61.0/sobjects/Account/123",
        status_code=204
    )
    
    res = mock_salesforce.sobjects.update("Account", "123", {"Name": "Updated"})
    assert res is None
    assert requests_mock.last_request.method == 'PATCH' 
