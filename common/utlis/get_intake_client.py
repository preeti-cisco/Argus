import pytest
import requests
import logging


logger = logging.getLogger(__name__)

class IntakeClient:
    """Simple API client to interact with a RESTful service."""


    def __init__(self, base_url, token):
        self.base_url = base_url

        self.auth_headers = {
            'Content-Type': 'application/json',
            'Accept': '*/*',
            'module-instance-id': '2eb13cb8-58e2-4620-ab2d-0dfbd545f5bb',
            'Authorization': f'Bearer {token}'
        }

    def intake_api_call(self, endpoint,  method ='GET', params=None, data= None, json=None):
        logger.info(f"Base URL: {self.base_url}/{endpoint}")
        response = requests.request(url=f"{self.base_url}/{endpoint}", method=method.upper(),
                                        headers=self.auth_headers, params=params, data=data, json=json)

        logger.info(f"Intake API Call response: {response.status_code} - {response.text}")
        return response



