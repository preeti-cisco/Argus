from time import timezone

from datetime import datetime
import pytest

class TestQueryDetections:

    severities = ["Low", "Medium", "High", "Critical", "Unknown"]

    def test_query_detections_default_filters(self, queryservice_client):
        response = queryservice_client.queryservice_api_call(endpoint='query/detections/search?')
        assert response.status_code == 200, f"Failed to query detections with default filters: {response.status_code} - {response.text}"
        print(response.text)

    def test_query_detections_for_one_year(self):
        current_utc_time = datetime.utcnow()
        current_utc_time = datetime.now(datetime.UTC)
        print(f"Current UTC time: {current_utc_time}")

    @pytest.mark.parametrize("severity", severities)
    def test_query_detections_different_severities(self, severity, queryservice_client):
        response = queryservice_client.queryservice_api_call(endpoint=f'query/detections/search?severity={severity}')
        assert response.status_code == 200, f"Failed to query detections with severity {severity}: {response.status_code} - {response.text}"
        print(f"Detections with severity {severity}: {response.text}")

    def test_query_detections_with_all_products(self, queryservice_client):
        response = queryservice_client.queryservice_api_call("query/products")

