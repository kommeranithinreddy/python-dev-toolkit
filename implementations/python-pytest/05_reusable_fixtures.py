import pytest

@pytest.fixture
def ticket():
    return {"id" : 101,
            "status" : "Open",
            "priority" : "High"
            }


def test_ticket_status(ticket):
    assert ticket["status"] == "Open"

def test_ticket_priority(ticket):
    assert ticket["priority"] == "High"
