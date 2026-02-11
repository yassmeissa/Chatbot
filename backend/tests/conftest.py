import pytest
import sys
import os

# Add backend directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.config import TestingConfig


@pytest.fixture
def app():
    """Create app for testing"""
    app = create_app(TestingConfig)
    return app


@pytest.fixture
def client(app):
    """Test client"""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Test runner"""
    return app.test_cli_runner()
