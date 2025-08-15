import json
import jwt
import base64

import requests

def get_dummy_token(num=1):

    """Return a dummy token for testing purposes."""
    token_list = []
    for curr in range(1,num+1):
        curr = str(curr)
        print(f"Generating token for org id: {curr}")
        data_body={
            "key": "test",
            "alg": "HS256",
            "claims": {
            "iss": "Online JWT Builder",
            "iat": 1592947540,
            "exp": 1624486766,
            "aud": [
                "sxo-ui"
            ],
            "https://schemas.cisco.com/iroh/identity/claims/user/email": "preeshah@cisco.com",
            "FirstName": "Preeti",
            "https://schemas.cisco.com/iroh/identity/claims/org/id": curr,
            "https://schemas.cisco.com/iroh/identity/claims/user/role": "admin",
            "https://schemas.cisco.com/iroh/identity/claims/user/scopes": ["ao"]
            }
        }
        headers = {'Content-Type': 'application/json'}
        data_body = json.dumps(data_body)

        response = requests.post(
            url="http://jwtbuilder.jamiekurtz.com/tokens",
            data=data_body,headers=headers
        )

        if response.status_code != 200:
            raise Exception(f"Failed to fetch dummy token: {response.status_code}, {response.text}")
        token = response.json().get('token')
        token_list.append(token)
    return token_list


class AuthFactory:
    """Factory class to create authentication objects based on configuration"""
    def __init__(self, token_url, client_id, client_secret):
        self.token_url = token_url
        self.client_id = client_id
        self.client_secret = client_secret
        self.token = None

    def get_auth_headers(self):
        """Get authentication headers."""
        if not self.token:
            self.token = self._fetch_token()
        return {'Authorization': f'Bearer {self.token}'}

    def fetch_token(self):
        """Fetch the authentication token."""
        response = requests.post(
            self.token_url,
            data={
                'grant_type': 'client_credentials',
                'client_id': self.client_id,
                'client_secret': self.client_secret
            }
        )
        if response.status_code != 200:
            raise Exception(f"Failed to fetch token: {response.status_code}, {response.text}")
        return response.json()['access_token']

