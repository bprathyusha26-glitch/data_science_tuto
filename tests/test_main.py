import pytest
from src.main import load_config

def test_load_config():
    config = load_config()
    assert isinstance(config, dict)
    assert 'project_name' in config