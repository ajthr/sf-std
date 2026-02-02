
import pytest

def test_query_execute(mock_salesforce, requests_mock):
    query_str = "SELECT Id, Name FROM Account"
    requests_mock.get(
        f"https://test.salesforce.com/services/data/v61.0/query?q={query_str}",
        json={"totalSize": 1, "done": True, "records": [{"Id": "123"}]},
        status_code=200
    )
    
    res = mock_salesforce.query(query_str)
    assert res["totalSize"] == 1
    assert res["records"][0]["Id"] == "123"
