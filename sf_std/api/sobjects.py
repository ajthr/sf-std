class SObjects:
    """
    Helper class for interacting with Standard Salesforce Objects (SObjects).
    """
    def __init__(self, client):
        self.parent = client

    def get(self, object_type, record_id, params={}):
        """
        Retrieve a specific record by ID.
        
        :param object_type: The SObject name (e.g., 'Account')
        :param record_id: The ID of the record
        :param params: Optional query parameters
        """
        return self.parent._request("GET", f"{self.parent.base_url}/services/data/v{self.parent.version}/sobjects/{object_type}/{record_id}", params=params)

    def create(self, object_type, data):
        """
        Create a new record.
        
        :param object_type: The SObject name (e.g., 'Account')
        :param data: Dictionary containing field data for the new record
        """
        return self.parent._request("POST", f"{self.parent.base_url}/services/data/v{self.parent.version}/sobjects/{object_type}", json=data)

    def update(self, object_type, record_id, data):
        """
        Update an existing record.
        
        :param object_type: The SObject name
        :param record_id: The ID of the record to update
        :param data: Dictionary containing fields to update
        """
        return self.parent._request("PATCH", f"{self.parent.base_url}/services/data/v{self.parent.version}/sobjects/{object_type}/{record_id}", json=data)

    def delete(self, object_type, record_id):
        """
        Delete a record.
        
        :param object_type: The SObject name
        :param record_id: The ID of the record to delete
        """
        return self.parent._request("DELETE", f"{self.parent.base_url}/services/data/v{self.parent.version}/sobjects/{object_type}/{record_id}")
