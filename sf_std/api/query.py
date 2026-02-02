class Query:
    """
    Helper class for executing SOQL queries.
    """
    def __init__(self, client):
        self.parent = client

    def __call__(self, query):
        """
        Execute a SOQL query.
        
        :param query: The SOQL query string
        :return: Dictionary containing query results
        """
        return self.parent._request("GET", f"{self.parent.base_url}/services/data/v{self.parent.version}/query?q={query}")
    