import os
import json
import time
from venv import logger

import pytest
import logging

from common.utlis.get_user_token import get_dummy_token
current_path = os.getcwd()


token_list = get_dummy_token(num=10)

@pytest.mark.parametrize('intake_client',  [('client-e222d871-54cc-443d-97ea-ae26424c5022', 'm89VQO6vC7gH7XYtjaOWyYSfjs3xN5FI9NzesDtKbWvV5XQ9crsxjg'), ('client-641be583-f9bf-4e46-8365-753b04c23189', '8-3vWfhiKYM8nA2H_0CWRY_1lr3aso_fGymeCbHTL8nZwRcvM6O_-A'), ('client-7dec3bf2-8d3b-4b8f-b1ab-12a74cde2c50', 'LIK0qDScdJoOmX78X1AG0LsASG-q3tIFHTcC3ciOtZpsMQsXXt_zJQ'), ('client-f75e4424-2116-4ffb-8180-b6cdd7599b7b', 'n2sYv0fNbZl4aq_DRWA7EQHyktctascqxL2HpPFOOHMjQ714rclmPQ'), ('client-da7e3b4d-c159-4fa9-8d1e-d615920e3985', 'VX0FGuH3k8mb1b8G-JafcsOc_7TJONylEalT1-DQ23XMlkB5Inls4g')], indirect=True)
#@pytest.mark.parametrize('intake_client',  [('client-e222d871-54cc-443d-97ea-ae26424c5022', 'm89VQO6vC7gH7XYtjaOWyYSfjs3xN5FI9NzesDtKbWvV5XQ9crsxjg')], indirect=True)
def test_detects_intake_api(intake_client):
    path = f'{current_path}/apis/finding_container/data_files/cs.json'
    with open(path, 'r') as f:
        data = json.load(f)
    response = intake_client.intake_api_call(endpoint='detection_findings', method="POST", json=data)
    assert response.status_code in (202, 400), f"Failed to detect intake API: {response.status_code} - {response.text}"
    print(response.text)

@pytest.mark.parametrize('intake_client',  [('client-e222d871-54cc-443d-97ea-ae26424c5022', 'm89VQO6vC7gH7XYtjaOWyYSfjs3xN5FI9NzesDtKbWvV5XQ9crsxjg'), ('client-641be583-f9bf-4e46-8365-753b04c23189', '8-3vWfhiKYM8nA2H_0CWRY_1lr3aso_fGymeCbHTL8nZwRcvM6O_-A'), ('client-7dec3bf2-8d3b-4b8f-b1ab-12a74cde2c50', 'LIK0qDScdJoOmX78X1AG0LsASG-q3tIFHTcC3ciOtZpsMQsXXt_zJQ'), ('client-f75e4424-2116-4ffb-8180-b6cdd7599b7b', 'n2sYv0fNbZl4aq_DRWA7EQHyktctascqxL2HpPFOOHMjQ714rclmPQ'), ('client-da7e3b4d-c159-4fa9-8d1e-d615920e3985', 'VX0FGuH3k8mb1b8G-JafcsOc_7TJONylEalT1-DQ23XMlkB5Inls4g')], indirect=True)
#@pytest.mark.parametrize('intake_client',  [('client-e222d871-54cc-443d-97ea-ae26424c5022', 'm89VQO6vC7gH7XYtjaOWyYSfjs3xN5FI9NzesDtKbWvV5XQ9crsxjg')], indirect=True)
def test_detects_intake_api_invalid_json(intake_client):
    path = f'{current_path}/apis/finding_container/data_files/invalid_json.json'
    with open(path, 'r') as f:
        data = json.load(f)
    response = intake_client.intake_api_call(endpoint='detection_findings', method="POST", json=data)
    assert response.status_code == 400, f"Failed to handle invalid JSON: {response.status_code} - {response.text}"
    print(response.text)


@pytest.mark.parametrize('intake_client_token', token_list, indirect=True)
def test_detects_dummy_token(intake_client_token):
    path = f'{current_path}/apis/finding_container/data_files/data_body'
    with open(path, 'rb') as f:
        data = f.read()
    data_body = json.loads(data.decode('utf-8'))
    response = intake_client_token.intake_api_call(endpoint='custom_detection_findings', method="POST", json=data_body)
    assert response.status_code in (202,400), f"Health check failed with status code {response.status_code} : {response.text}"
    print(f"{response.status_code} - {response.text}")
