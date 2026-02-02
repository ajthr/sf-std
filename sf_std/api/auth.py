import requests

class SalesforceAuth:
    """
    Handles authentication with the Salesforce API using Client Credentials flow.
    """
    def __init__(self, base_url, client_id, client_secret):
        """
        Initialize the SalesforceAuth handler.

        :param base_url: The Salesforce instance URL (e.g., https://your-instance.salesforce.com)
        :param client_id: The Connected App Client ID
        :param client_secret: The Connected App Client Secret
        """
        self.auth_url = f"{base_url}/services/oauth2/token"
        self.client_id = client_id
        self.client_secret = client_secret

        self.access_token = None
        self.instance_url = None
        self.login()

    def login(self):
        """
        Authenticates with Salesforce and retrieves an access token.
        
        :return: The JSON response from the auth endpoint.
        """
        payload = {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }

        response = requests.post(self.auth_url, data=payload)

        if response.status_code == 200:
            data = response.json()
            self.access_token = data['access_token']
            self.instance_url = data['instance_url']
        
        return response.json()
