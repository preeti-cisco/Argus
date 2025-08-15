import os
import pytest

def test_health_check(queryservice_client):
    """Test to check the health of the query service."""
    response = queryservice_client.queryservice_api_call(endpoint='healthcheck')
    assert response.status_code == 200, f"Health check failed with status code {response.status_code} : {response.text}"
    assert response.json().get('status') == 'healthy', "Health check did not return 'healthy' status"
    print("Query service health check passed successfully.")
    #pytest.log.info("Query service health check passed successfully.")

def test_basics():
    path =os.getcwd()
    print(f"Current working directory: {path}")