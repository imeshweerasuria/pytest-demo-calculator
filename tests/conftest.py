import pytest

@pytest.fixture
def sample_numbers():
    # shared test data for multiple tests
    return {"a": 10, "b": 5}