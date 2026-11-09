import pytest


@pytest.fixture
def ticket_id():
    return 101

def test_ticket_id(ticket_id):
    assert ticket_id == 101

 