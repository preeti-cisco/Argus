import os
from email.policy import default
import logging

import pytest
import requests
import yaml

from common.utlis.get_api_client import APIClient
from common.utlis.get_intake_client import IntakeClient
from common.utlis.get_user_token import AuthFactory, get_dummy_token


def load_config():
    """Load configuration from a YAML file."""
    current_path = os.getcwd()
    print(f"Current working directory: {current_path}")
    config_path = f'{current_path}/config.yaml'

    with open(config_path, 'r', encoding='utf-8') as stream:
        return yaml.safe_load(stream)

def get_current_env(request, config):
    """Get the current environment configuration based on the pytest request."""
    env = request.config.getoption("--env", default="test")
    return config['env']


def pytest_addoption(parser):
    """Add custom command line options for pytest."""
    parser.addoption("--env", default="test", action="store", help="Environment to run tests against")

@pytest.fixture(scope='session')
def config(request):
    """Fixture to load configuration."""
    env = request.config.getoption("--env", default="test")
    configs= load_config()["environments"]
    print(f"Using environment configuration: {env}")
    if env not in configs:
        raise ValueError(f"Environment '{env}' not found in configuration.")
    return configs[env]

def pytest_configure(config):
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s',
                        handlers=[logging.FileHandler("test_log.log"), logging.StreamHandler()])

@pytest.fixture(autouse=True)
def logging_func(request):
    logger = logging.getLogger(request.node.name)
    logger.info(f"Starting test: {request.node.name}")
    yield
    logger.info(f"Finished test: {request.node.name}")

@pytest.fixture(scope='session')
def bearer_token(config):
    """Fixture to get the bearer token for authentication."""
    auth_factory = AuthFactory(
        token_url=config['token_url'],
        client_id=config['client_id'],
        client_secret=config['client_secret']
    )
    token = auth_factory.fetch_token()
    if not token:
        raise RuntimeError("Failed to fetch bearer token.")
    yield token

@pytest.fixture(scope='session')
def get_all_org_creds(config):
    """Get all organization credentials from the configuration."""
    org_creds = []
    for org, creds in config['orgs'].items():
        if 'client_id' in creds and 'client_secret' in creds:
            org_creds.append((creds['client_id'], creds['client_secret']))
        else:
            raise ValueError(f"Missing client_id or client_secret for organization: {org}")
    return org_creds

def get_user_token(client_id, client_secret):
    """Get user token using client ID and secret."""
    token_url = "https://visibility.int.iroh.site/iroh/oauth2/token"
    auth_factory = AuthFactory(token_url, client_id, client_secret)
    return auth_factory.fetch_token()

@pytest.fixture
def queryservice_client(config, bearer_token):
    """    Returns an API client for the query service  """
    return APIClient(base_url=config['base_url'], token=bearer_token)

# @pytest.fixture
# def intake_client(config, bearer_token):
#     """    Returns an API client for the intake service  """
#     return IntakeClient(base_url=config['dev1_url'], token=bearer_token)


@pytest.fixture
def intake_client(request, config):
    """    Returns an API client for the intake service  """
    client_id, client_secret = request.param
    print(f"Using client_id: {client_id} and client_secret: {client_secret} for intake client.")
    token = get_user_token(client_id=client_id, client_secret=client_secret)
    yield IntakeClient(base_url=config['intake_url'], token=token)


@pytest.fixture
def intake_client_token(request, config):
    """    Returns an API client for the intake service  """
    #token = get_dummy_token()
    token = request.param
    print(f"----------------------------------------Using token: {token} for intake client.")
    yield IntakeClient(base_url=config['dev1_url'], token=token)