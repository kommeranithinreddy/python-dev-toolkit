# Python pytest --- Concepts, Implementation, and Revision Notes

> Purpose: Keep this file as a practical reference for writing, running,
> and debugging tests in the `agentic-ai-engineering` repository.
> Examples use ticket-related code and pytest.

## 1. What pytest does

`pytest` is a Python testing framework. It discovers test functions,
runs them, and reports whether they pass or fail.

Use tests to verify behavior: - expected output for valid input -
rejection of invalid input - exception behavior - edge cases -
interactions with dependencies

A passing test means the behavior covered by that test matched its
expectation. It does not prove the entire application is correct.

### Install

Inside the project's virtual environment:

``` powershell
python -m pip install pytest
```

Check the installation:

``` powershell
python -m pytest --version
```

Run pytest through Python. This also avoids relying on a separate
`pytest.exe` command being available on PATH:

``` powershell
python -m pytest
```

## 2. Test discovery

By default, pytest discovers: - files named `test_*.py` or `*_test.py` -
functions whose names begin with `test_` - test classes named `Test...`
(classes should not define `__init__`)

Example:

``` python
def test_ticket_status():
    assert "Open" == "Open"
```

This function is discoverable.

``` python
def ticket_status():
    assert "Open" == "Open"
```

This function is not discovered automatically because its name does not
start with `test_`.

**Remember:** a test file can contain ordinary helper functions. They do
not become tests unless they match discovery rules.

## 3. Running tests

Run all tests discovered from the current directory:

``` powershell
python -m pytest
```

Run a particular file:

``` powershell
python -m pytest implementations/python-pytest/02_test_execution.py
```

Run one test function:

``` powershell
python -m pytest implementations/python-pytest/02_test_execution.py::test_ticket_status
```

Show test names and detailed outcomes:

``` powershell
python -m pytest -v
```

Stop after the first failure:

``` powershell
python -m pytest -x
```

Useful output markers: - `.` --- test passed - `F` --- test assertion
failed - `E` --- error occurred during setup or execution - `s` --- test
skipped

A **failure** generally means the test ran and an assertion did not
match. An **error** generally means pytest could not complete the test
normally, such as a fixture/setup error or an unexpected exception.

## 4. Assertions

Use Python's `assert` statement to compare actual behavior with an
expected result.

``` python
def test_ticket_status():
    status = "Open"
    assert status == "Open"
```

The basic pattern is:

``` python
assert actual == expected
```

Other useful checks:

``` python
assert ticket_id > 0
assert status in ["Open", "In Progress", "Resolved"]
assert ticket is not None
assert "status" in ticket
```

When an assertion fails, pytest displays the expression and values to
help diagnose the mismatch.

### Common mistake: checking the wrong direction

``` python
assert "High" in priority
```

This checks whether the text `"High"` is contained inside the value of
`priority`.

To check whether a priority is one of the allowed values:

``` python
assert priority in ["High", "Medium", "Low"]
```

## 5. Test valid, invalid, and edge-case inputs

Tests should cover different meaningful behaviors, not just the happy
path.

For a ticket ID, possible cases: - valid positive ID, such as `101` -
invalid zero, such as `0` - invalid negative ID, such as `-1`

For ticket priority: - allowed values: `"Low"`, `"Medium"`, `"High"` -
invalid value: `"Urgent"` - missing value or wrong type, depending on
the validation contract

Do not add cases just to increase the test count. Choose cases that
exercise expected behavior and failure paths.

## 6. Testing exceptions

Use `pytest.raises()` when a function is expected to raise an exception.

``` python
import pytest

def validate_ticket_id(ticket_id):
    if ticket_id <= 0:
        raise ValueError("ticket_id must be greater than 0")
    return ticket_id

def test_invalid_ticket_id():
    with pytest.raises(ValueError):
        validate_ticket_id(0)
```

The test passes when `ValueError` is raised inside the context. If no
matching exception is raised, the test fails.

Test valid input separately:

``` python
def test_valid_ticket_id():
    assert validate_ticket_id(101) == 101
```

### Check the exception message

When the message is part of the function's expected contract:

``` python
def test_invalid_ticket_id_message():
    with pytest.raises(ValueError, match="greater than 0"):
        validate_ticket_id(0)
```

Use message checks only when the exact message matters to the
application. Otherwise, checking the exception type is often enough.

## 7. Fixtures

A fixture provides data or setup that a test needs.

``` python
import pytest

@pytest.fixture
def ticket_id():
    return 101

def test_ticket_id(ticket_id):
    assert ticket_id == 101
```

How it works: 1. `@pytest.fixture` marks `ticket_id` as a fixture. 2.
The test requests it by using `ticket_id` as a parameter. 3. Pytest runs
the fixture and passes its returned value into the test.

Do not call a fixture directly:

``` python
# Do not do this:
ticket_id()
```

Request it as a test parameter instead.

## 8. Reusable fixtures

One fixture can supply fields to multiple tests.

``` python
import pytest

@pytest.fixture
def ticket():
    return {
        "id": 101,
        "status": "Open",
        "priority": "High",
    }

def test_ticket_status(ticket):
    assert ticket["status"] == "Open"

def test_ticket_priority(ticket):
    assert ticket["priority"] == "High"
```

The tests use the same fixture definition, so the data is maintained in
one place.

### Fixture scope

The default scope is `function`. Pytest runs the fixture separately for
each test function. Each test normally receives a fresh result from the
fixture.

Other scopes exist (`class`, `module`, `package`, `session`), but use
the default unless shared setup is genuinely needed. Wider scopes can
preserve state between tests and make tests harder to isolate.

## 9. Parameterization

`@pytest.mark.parametrize` runs the same test function with multiple
input values.

``` python
import pytest

@pytest.mark.parametrize("priority", ["High", "Medium", "Low"])
def test_ticket_priority(priority):
    assert priority in ["High", "Medium", "Low"]
```

Pytest runs this function three times, once per value.

The decorator contains: - the parameter name (`"priority"`) - the list
of values (`["High", "Medium", "Low"]`)

Parameterization is useful when the behavior is the same but the input
changes. It avoids duplicating nearly identical test functions.

**Important:** This example checks membership in a list. To test an
application's actual validation, call the validation function and assert
its result or expected exception.

## 10. Mocking

A mock replaces a dependency during a test. It lets the test control
what that dependency returns and verify how it was called.

Mocks are useful for dependencies such as: - external API calls -
database access - email or notification services - other functions whose
behavior is not the subject of the test

Example:

``` python
from unittest.mock import Mock

mock_function = Mock()
mock_function.return_value = {
    "id": 101,
    "status": "open",
}

def test_ticket_status():
    result = mock_function(101)

    assert result["status"] == "open"
    mock_function.assert_called_once_with(101)
```

### Mock concepts

**Create a mock callable:**

``` python
mock_function = Mock()
```

**Set its return value:**

``` python
mock_function.return_value = {"id": 101}
```

When the mock is called, it returns that value.

**Verify it was called:**

``` python
mock_function.assert_called()
```

**Verify it was called once:**

``` python
mock_function.assert_called_once()
```

**Verify call arguments:**

``` python
mock_function.assert_called_once_with(101)
```

This checks both the number of calls and the argument.

### Keep mock calls inside the test

Do not call a mock at module level and then assert it was called once
inside a test. Module-level calls happen before the test executes and
can change its call count.

Instead:

``` python
def test_ticket_status():
    result = mock_function(101)

    assert result["status"] == "open"
    mock_function.assert_called_once_with(101)
```

### Mocking boundary

Mock the dependency, not the behavior the test is supposed to verify. If
every component is mocked, the test may only prove that the mocks behave
as configured.

Unit tests with mocks should be complemented by integration tests where
real components are connected.

## 11. A practical test layout

For a small Python module, a simple layout is:

``` text
your_package/
    ticket.py
tests/
    test_ticket.py
```

Keep tests grouped by behavior or module. For the current focused pytest
practice files, the existing `implementations/python-pytest/` folder is
fine.

As the Stage 0 CLI becomes a real application, use a `tests/` directory
near the application code and name test files `test_*.py`.

## 12. Debugging a failing test

When a test fails:

1.  Read the exact test name in pytest output.
2.  Identify whether it is `F` (assertion failure) or `E`
    (execution/setup error).
3.  Read the assertion diff or traceback.
4.  Check the actual value and expected value.
5.  Fix the implementation or the test expectation---whichever is
    incorrect.
6.  Run the specific failing test first.
7.  Run the relevant test file after it passes.

Example:

``` powershell
python -m pytest path/to/test_file.py::test_name -v
```

Avoid changing several unrelated things at once. A focused rerun makes
the cause easier to identify.

## 13. Useful commands

``` powershell
# Run all tests
python -m pytest

# Run a particular file
python -m pytest implementations/python-pytest/07_mocking.py

# Run one test function
python -m pytest implementations/python-pytest/07_mocking.py::test_ticket_status

# Show test names and outcomes
python -m pytest -v

# Stop at first failure
python -m pytest -x
```

Run commands from the repository root unless the path is adjusted for
your current directory.

## 14. Stage 0 CLI application checklist

Apply these concepts to the Stage 0 CLI that reads ticket data from JSON
and validates it with Pydantic.

-   [ ] Read ticket JSON from a file.
-   [ ] Validate ticket data with the Pydantic model.
-   [ ] Test valid ticket input.
-   [ ] Test invalid ticket input.
-   [ ] Test important validation edge cases.
-   [ ] Test expected exceptions or error handling.
-   [ ] Use fixtures for shared ticket data where helpful.
-   [ ] Use parameterization for repeated input cases where it improves
    clarity.
-   [ ] Mock external dependencies only where needed.
-   [ ] Keep at least three focused pytest tests.
-   [ ] Confirm tests are discovered and run from the project
    environment.

The Stage 0 CLI does not require an LLM or FastAPI.

## 15. Quick revision

  ------------------------------------------------------------------------------
  Concept                             Remember
  ----------------------------------- ------------------------------------------
  Discovery                           pytest finds test files and functions by
                                      naming conventions

  Test function                       Name starts with `test_`

  Run all                             `python -m pytest`

  Verbose                             `python -m pytest -v`

  Assertion                           `assert actual == expected`

  Expected exception                  `with pytest.raises(ExceptionType): ...`

  Fixture                             Reusable setup/data requested as a test
                                      parameter

  Fixture scope                       Function scope is default; fixture runs
                                      separately for each test

  Parameterization                    Same test runs with several input values

  Mock                                Controlled replacement for a dependency

  Call assertion                      `mock.assert_called_once_with(...)`

  Debugging                           Run the failing test directly, inspect
                                      output, then rerun
  ------------------------------------------------------------------------------
