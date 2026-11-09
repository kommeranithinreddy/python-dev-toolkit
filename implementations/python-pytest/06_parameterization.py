import pytest

@pytest.mark.parametrize("priority", ["High", "Medium", "Low"])
def test_ticket_priority(priority):
    assert priority in ["High", "Medium", "Low"]