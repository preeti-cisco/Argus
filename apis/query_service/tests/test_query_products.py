import pytest

def test_query_products(queryservice_client):
    response = queryservice_client.queryservice_api_call("query/products")
    assert response.status_code == 200, f"Failed to query products: {response.status_code} - {response.text}"
    print(response.text)