from unittest.mock import Mock


mock_function = Mock()
mock_function.return_value = {"id" : 101,
                              "status" : "open"}


def test_ticket_status():
    result = mock_function(101)

    assert result["status"] == "open"
    mock_function.assert_called_once_with(101)

