import os
import json
import time
from venv import logger

import pytest
import logging
import requests

from common.utlis.get_user_token import get_dummy_token
from conftest import get_all_org_creds, get_user_token

current_path = os.getcwd()

org_creds =[]
token_list = get_dummy_token(num=100)


@pytest.mark.parametrize('intake_client',  [('client-e222d871-54cc-443d-97ea-ae26424c5022', 'm89VQO6vC7gH7XYtjaOWyYSfjs3xN5FI9NzesDtKbWvV5XQ9crsxjg')], indirect=True)
def test_intake_healthcheck(intake_client):
    response= intake_client.intake_api_call(endpoint='healthcheck')
    assert response.status_code == 200, f"Health check failed with status code {response.status_code} : {response.text}"
    print("Intake service health check passed successfully.")

#@pytest.mark.parametrize('intake_client',  [('client-e222d871-54cc-443d-97ea-ae26424c5022', 'm89VQO6vC7gH7XYtjaOWyYSfjs3xN5FI9NzesDtKbWvV5XQ9crsxjg'), ('client-641be583-f9bf-4e46-8365-753b04c23189', '8-3vWfhiKYM8nA2H_0CWRY_1lr3aso_fGymeCbHTL8nZwRcvM6O_-A'), ('client-7dec3bf2-8d3b-4b8f-b1ab-12a74cde2c50', 'LIK0qDScdJoOmX78X1AG0LsASG-q3tIFHTcC3ciOtZpsMQsXXt_zJQ'), ('client-f75e4424-2116-4ffb-8180-b6cdd7599b7b', 'n2sYv0fNbZl4aq_DRWA7EQHyktctascqxL2HpPFOOHMjQ714rclmPQ'), ('client-da7e3b4d-c159-4fa9-8d1e-d615920e3985', 'VX0FGuH3k8mb1b8G-JafcsOc_7TJONylEalT1-DQ23XMlkB5Inls4g')], indirect=True)
@pytest.mark.parametrize('intake_client',  [('client-e222d871-54cc-443d-97ea-ae26424c5022', 'm89VQO6vC7gH7XYtjaOWyYSfjs3xN5FI9NzesDtKbWvV5XQ9crsxjg')], indirect=True)
def test_validate_intake_api(intake_client):
    time.sleep(2)
    count = 0
    path = f'{current_path}/apis/finding_container/data_files/data_body'
    with open(path, 'rb') as f:
        data = f.read()
    response = intake_client.intake_api_call(endpoint='validate_bundle', method = "POST", data=data)
    assert response.status_code in (200, 400), f"Failed to validate intake API: {response.status_code} - {response.text}"
    logger.info(f"Intake API response for {intake_client}: {response.status_code} - {response.text}")
    if response.status_code == 500:
        count += 1
    print(f"Total 500 failures: {count}")

def test_validate_intake_api_invalid_json(intake_client):
    path = f'{current_path}/apis/finding_container/data_files/invalid_json.json'
    with open(path, 'r') as f:
        data = json.load(f)
    response = intake_client.intake_api_call(endpoint='validate_bundle', method="POST", json=data)
    assert response.status_code == 400, f"Failed to handle invalid JSON: {response.status_code} - {response.text}"
    print(response.text)


def test_validate_intake_multiple_json(intake_client):
    path = f'{current_path}/apis/finding_container/data_files/array_of_jsons.json'
    with open(path, 'r') as f:
        data = json.load(f)
    response = intake_client.intake_api_call(endpoint='validate_bundle', method="POST", json=data)
    assert response.status_code in 200, f"Failed to validate multiple JSON: {response.status_code} - {response.text}"
    print(response.text)

def test_basics(get_all_org_creds):
    global org_creds
    org_creds= get_all_org_creds
    print(org_creds)

@pytest.mark.parametrize('intake_client_token', token_list, indirect=True)
def test_validate_dummy_token(intake_client_token):
    path = f'{current_path}/apis/finding_container/data_files/data_body'
    with open(path, 'rb') as f:
        data = f.read()
    data_body = json.loads(data.decode('utf-8'))
    response = intake_client_token.intake_api_call(endpoint='validate_bundle', method="POST", json=data_body)
    assert response.status_code == 200, f"Health check failed with status code {response.status_code} : {response.text}"
    print(f"{response.status_code} - {response.text}")


def test_token():
    temp_token = get_dummy_token()
    print(f"Length of tokens : {len(temp_token)}: \n\n {temp_token}")


class TestIntake:


    @pytest.mark.parametrize('my_token', token_list)
    def test_intake_api_call(self, my_token):
        headers = {
            'Content-Type': 'application/json',
            'Accept': '*/*',
            'Authorization': f'Bearer {my_token}'
        }
        #print(f"Headers: {type(headers)} : \n{headers}")
        path = f'{current_path}/apis/finding_container/data_files/data_body'

        with open(path, 'rb') as f:
            data = f.read()

        data_body = data.decode('utf-8')
        data_body = json.loads(data_body)


        response = requests.post(url="https://findings.sxo-dev1.ao-local.com/api/v1/validate_bundle",
                                    headers=headers,  json=data_body)
        print(f"Response: {response.status_code} - {response.text}")
