# sf-std

A standard Python client for the Salesforce API.

## Installation

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```python
from sf_std.client import Salesforce
from sf_std.constants import SObjects

# 1. Initialize the Client
INSTANCE_URL = "https://your-instance.salesforce.com"
CLIENT_ID = "your-client-id"
CLIENT_SECRET = "your-client-secret"

sf = Salesforce(
    base_url=INSTANCE_URL,
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    version="61.0" # Optional, defaults to 61.0
)

print(f"Connected! Access Token: {sf.auth.access_token}")

# 2. Execute SOQL Query
print("\n--- Querying Accounts ---")
query_result = sf.query("SELECT Id, Name FROM Account LIMIT 5")
for record in query_result.get('records', []):
    print(f"ID: {record['Id']}, Name: {record['Name']}")

# 3. Create a new SObject
print("\n--- Creating a new Account ---")
new_account = sf.sobjects.create(SObjects.ACCOUNT, {
    "Name": "Test Account via sf-std",
    "BillingCity": "San Francisco"
})
print("Create Response:", new_account)
account_id = new_account.get('id')

if account_id:
    # 4. Get SObject Details
    print(f"\n--- Retrieving Account {account_id} ---")
    account_details = sf.sobjects.get(SObjects.ACCOUNT, account_id)
    print("Account Details:", account_details)

    # 5. Update SObject
    print(f"\n--- Updating Account {account_id} ---")
    update_response = sf.sobjects.update(SObjects.ACCOUNT, account_id, {
        "BillingCity": "New York"
    })
    # Note: Update returns None (204 No Content) on success
    print("Update successful." if update_response is None else f"Update failed: {update_response}")

    # 6. Delete SObject
    print(f"\n--- Deleting Account {account_id} ---")
    delete_response = sf.sobjects.delete(SObjects.ACCOUNT, account_id)
    print("Delete successful." if delete_response is None else f"Delete failed: {delete_response}")

```

## Running Tests

To run the test suite:

```bash
pip install pytest requests-mock
python -m pytest
```
