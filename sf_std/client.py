import requests
from sf_std.api.auth import SalesforceAuth
from sf_std.api.sobjects import SObjects
from sf_std.api.query import Query

class Salesforce:
    """
    Main Salesforce API client.
    Exposes access to SObjects and SOQL queries.
    """
    def __init__(self, base_url, client_id, client_secret, version="61.0"):
        """
        Initialize the Salesforce client.

        :param base_url: The Salesforce instance URL
        :param client_id: OAuth Client ID
        :param client_secret: OAuth Client Secret
        :param version: API Version (default: "61.0")
        """
        self.version = version
        self.base_url = base_url
        self.client_id = client_id
        self.client_secret = client_secret

        self.session = requests.Session()
        self.auth = SalesforceAuth(base_url, client_id, client_secret)

        self.sobjects = SObjects(self)
        self.query = Query(self)

    @property
    def headers(self):
        """Returns the auth headers for requests."""
        return {
            "Authorization": f"Bearer {self.auth.access_token}",
            "Content-Type": "application/json"
        }

    def _request(self, method, url, **kwargs):
        """
        Internal method to handle requests, including token refresh logic.
        
        :param method: HTTP method (GET, POST, etc.)
        :param url: Full URL for the request
        :param kwargs: Additional arguments passed to requests.request
        :return: JSON response or None if status is 204
        """
        kwargs['headers'] = self.headers
        
        response = self.session.request(method, url, **kwargs)

        if response.status_code == 401:
            print("Token expired. Refreshing...")
            self.auth.login()
            
            kwargs['headers'] = self.headers
            response = self.session.request(method, url, **kwargs)
            
        response.raise_for_status()
        if response.status_code == 204:
            return None
        return response.json()
    