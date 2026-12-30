# S03 (M0.1) — Testing with `pytest` (Quick-Review Notes)

> **One-line summary:** `pytest` lets you automatically test your Python functions with fake data, reusable setups, multiple inputs, offline mocked APIs, and expected errors—without manually adding `print()` statements.

---

## 1. Unit Testing & the AAA Pattern
Test one small function at a time, independently.

**3 Rules of `pytest`:**
1. Test file name starts with **`test_`** (e.g., `test_utils.py`).
2. Test function name starts with **`test_`** (e.g., `test_is_valid_api_key`).
3. Use Python's **`assert`** (`True` = PASS, `False` = FAIL).

**AAA Pattern (how to write every test):**
* **Arrange:** Prepare the input data.
* **Act:** Call the function being tested.
* **Assert:** Check that the output matches what you expect.

```python
def test_is_valid_api_key():
    # Arrange
    sample = "sk-239hsdlnfpo"
    # Act
    result = is_valid_api_key(sample)
    # Assert
    assert result is True  # Better than `== True`
```

---

## 2. Fixtures (`@pytest.fixture`)
> **Mental model:** Reusable setup code (like FastAPI `Depends(get_db)`). Write the setup once, inject it into any test function by passing the fixture name as a parameter.

* Use **`return`** when you only need setup.
* Use **`yield`** when you need **cleanup (teardown)** after the test finishes (PASS or FAIL):

```python
@pytest.fixture
def db_connection():
    conn = connect_to_test_db()  # Setup
    yield conn                   # Hand over to test
    conn.close()                 # Teardown (runs after test ends)
```

* **Important:** The parameter name in your test function **must match** the `@pytest.fixture` function name, or `pytest` throws `fixture '...' not found`.
* **Default scope:** `scope="function"` (fresh data per test). Use `scope="session"` only for expensive read-only resources; mutating shared session data can cause state leakage between tests.

---

## 3. Parametrize (`@pytest.mark.parametrize`)
> **Mental model:** One test function, many inputs. Keeps tests DRY.

```python
@pytest.mark.parametrize(
    "api_key, expected",
    [
        ("sk-1234khd488", True),
        ("pk-34ihrou004", False),
        ("sk-480jg", False),
        ("", False),
    ],
)
def test_is_valid_api_key_multiple(api_key, expected):
    assert is_valid_api_key(api_key) is expected
```

* If one tuple fails, **`pytest` still runs all the other tuples** and tells you exactly which input failed.

---

## 4. Mocking External APIs (`@patch` + `MagicMock`)
> **Mental model:** When testing AI/LLM code, never call real APIs during unit tests (slow, costs credits, needs internet, non-deterministic LLM outputs). Swap the real call with a fake one offline.

**Two pieces that work together:**
1. **`@patch("utils.requests.post")`:** Temporarily replaces `requests.post` *inside the file where it is called* (`utils.py`) with a fake function, and automatically passes that fake function into your test as the first argument (`mock_post`).
2. **`MagicMock()`:** A flexible "blank" object that accepts any method/attribute call (like `.raise_for_status()` and `.json()`) without crashing—unlike a plain `dict`.

```python
@pytest.fixture
def fake_response():
    mock_resp = MagicMock()
    mock_resp.raise_for_status.return_value = None
    mock_resp.json.return_value = {"summary": "Short AI summary."}
    return mock_resp

@patch("utils.requests.post")
def test_fetch_summary_success(mock_post, fake_response):
    mock_post.return_value = fake_response  # Wire fake response to fake post

    result = fetch_summary("This is a long article about Python.")

    assert result == "Short AI summary."
    mock_post.assert_called_once()
```

* **Trade-off:** Only mock external systems you don't own (APIs, DB, time). Over-mocking can hide real API schema changes.

---

## 5. Edge Cases & `pytest.raises`
> **Mental model:** `with pytest.raises(ValueError):` works like a strict `try...except` for tests—it **PASSES** if the expected error is raised, and **FAILS** if *no error* (or a different error) is raised.

```python
@pytest.mark.parametrize("bad_input", ["", "   ", None])
def test_fetch_summary_empty_input_raises_error(bad_input):
    with pytest.raises(ValueError, match="cannot be empty"):
        fetch_summary(bad_input)
```

| What happens inside `with pytest.raises(ValueError):` | Test result |
| :--- | :--- |
| Raises `ValueError` (matching message) | **PASSED** |
| Runs cleanly with **no error** (e.g., `"Valid text"`) | **FAILED** (`DID NOT RAISE ValueError`) |
| Raises a different error (e.g., `TypeError`) | **FAILED** |

---

## One-Glance Cheat Sheet

| Concept | Syntax | When to use |
| :--- | :--- | :--- |
| **Unit test** | `def test_...(): assert ...` | Test one function independently |
| **Fixture** | `@pytest.fixture` (+ `yield`) | Reuse setup & cleanup across tests |
| **Parametrize** | `@pytest.mark.parametrize(...)` | Run the same test on many inputs |
| **Mocking** | `@patch("file.mod.func")` + `MagicMock()` | Test code offline without real API calls |
| **Error edge case** | `with pytest.raises(ValueError):` | Confirm bad inputs raise the right error |

## Running Tests
```bash
pytest -v   # Verbose output showing every test and parametrized case
```