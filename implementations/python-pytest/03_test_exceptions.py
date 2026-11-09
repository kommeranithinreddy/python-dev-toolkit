import pytest


def validate_ticket(ticket_id):
    if ticket_id <= 0:
        raise ValueError("ticket_id must be greater than 0")

    return ticket_id

def test_invalid_ticket():
    ticket_id = 0
    with pytest.raises(ValueError):
        validate_ticket(ticket_id)

