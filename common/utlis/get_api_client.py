import requests

class APIClient:
    """Simple API client to interact with a RESTful service."""
    def __init__(self, base_url, token):
        self.base_url = base_url
        self.auth_headers = {'Authorization': f'Bearer {token}'}

    def queryservice_api_call(self, endpoint, method = 'GET', params=None):
        response = requests.get(f"{self.base_url}/{endpoint}", headers=self.auth_headers, params=params)
        return response
