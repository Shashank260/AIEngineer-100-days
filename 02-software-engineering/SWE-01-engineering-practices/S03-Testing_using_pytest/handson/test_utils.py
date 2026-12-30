import pytest
from utils import is_valid_api_key

def test_is_valid_api_key():
    # Arrange
    raw = "sk-b4kj3wu480"

    # Act
    result = is_valid_api_key(raw)

    # Assert
    assert result is True

# for reusable setup
@pytest.fixture
def sample_api():
    return {"api_key":"sk-234098hd94h"}

def test_is_valid_api_key_reusable_setup(sample_api):
    assert is_valid_api_key(sample_api["api_key"]) is True

# testing multiple inputs
@pytest.mark.parametrize(
    "api_key, expected",
    [
        ("sk-1234khd488", True),
        ("pk-34ihrou004", False),
        ("sk-480jg", False),
        ("",False)
    ],
)
    
def test_is_valid_api_key_with_multiple_inputs(api_key, expected):
    assert is_valid_api_key(api_key) is expected