import os
import pytest

@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    """
    Automatically configures the environment variables required for execution 
    before any unit tests are triggered. Prevents production token leaks.
    """
    # Overriding standard config settings to safe dummy parameters for tests
    os.environ["APP_ENV"] = "testing"
    os.environ["GROQ_API_KEY"] = "mock_test_key_xyz_123"
    os.environ["HOST"] = "127.0.0.1"
    os.environ["PORT"] = "8001"
    
    yield
    
    # Optional cleanup actions can be declared here after test session closes