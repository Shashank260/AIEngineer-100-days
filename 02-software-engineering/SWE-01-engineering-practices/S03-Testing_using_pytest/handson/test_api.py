import pytest
from utils import fetch_summary
from unittest.mock import patch,MagicMock

@pytest.fixture # Creates a fake object, methods and their returns
def mock_response():
    mock_resp = MagicMock()
    mock_resp.raise_for_status.return_value = None
    mock_resp.json.return_value = {"summary":"Short AI summary."}
    return mock_resp

@patch("utils.requests.post") # Replaces the method and places a fake one
def test_fetch_summary_success(mock_post, mock_response):
    mock_post.return_value = mock_response

    result = fetch_summary("This is a long article anout python.")

    assert result == "Short AI summary."
    mock_post.assert_called_once()

# Edge case testing- Testing Error throwing inputs only
# this should throw error for all inputs
@pytest.mark.parametrize("bad_input",["","  ", None])

def test_fetch_summary_empty_input_raises_error(bad_input):
    with pytest.raises(ValueError, match="cannot be empty"):#to check error handling for rare/wrong inputs
        fetch_summary(bad_input)


    