# S02 — Python Project Structure, Dependency Management and Configuration

## Module Objective

Understand how to write clean, maintainable Python code and organize it into production-ready projects.

By the end of this module, we should be able to:

- Write clean and idiomatic Python code.
- Understand Python's core data structures and their behaviour.
- Use type hints and Pydantic models for data validation.
- Understand mutability, scope, closures and decorators.
- Perform file operations and work with JSON.
- Handle exceptions properly.
- Manage application configuration and environment variables.
- Manage dependencies using `uv`.
- Organize Python code using modules, packages and project structures.

---

# M0.1 — Clean and Idiomatic Python

## 1. What is Clean Python Code?

**What?**

Clean Python code is code that is easy to read, understand, maintain and modify.

Idiomatic Python means writing code using established Python conventions and language features.

**Why?**

- Improves readability.
- Makes debugging easier.
- Reduces unnecessary complexity.
- Helps other developers understand the code.
- Improves maintainability in large applications.

**How?**

Follow these practices:

### A. Use meaningful variable and function names

```python
# Bad
x = 100
y = 200

# Good
total_price = 100
discount = 200
```

### B. Follow PEP 8 conventions

PEP 8 is the official Python style guide.

| Element | Convention | Example |
| --- | --- | --- |
| Variables | snake_case | `user_name` |
| Functions | snake_case | `calculate_total()` |
| Classes | PascalCase | `UserAccount` |
| Constants | UPPER_CASE | `MAX_RETRIES` |
| Modules | lowercase | `database.py` |

### C. Use functions to avoid repetition

```python
def calculate_area(length, width):
    return length * width

area1 = calculate_area(10, 5)
area2 = calculate_area(20, 5)
```

### D. Use context managers

```python
with open("data.txt", "r") as file:
    content = file.read()
```

The file is automatically closed after the `with` block finishes.

### E. Use list comprehensions when appropriate

```python
numbers = [1, 2, 3, 4, 5]

squares = [n ** 2 for n in numbers]
```

Output:

```text
[1, 4, 9, 16, 25]
```

Avoid making code unnecessarily compact. Readability is more important than reducing the number of lines.

---

# M0.2 — Core Python Data Structures

## 1. What are Data Structures?

**What?**

Data structures are ways of organizing and storing data so that it can be accessed and modified efficiently.

**Why?**

Different operations require different data structures.

For example:

- Lists are useful for ordered collections.
- Dictionaries are useful for key-value lookups.
- Sets are useful for uniqueness and membership checks.
- Tuples are useful for fixed collections.

## 2. List

**What?**

An ordered, mutable collection that allows duplicate elements.

**Why?**

Use lists when:

- Order matters.
- Elements need to be modified.
- Duplicate values are allowed.

**How?**

```python
numbers = [10, 20, 30]

numbers.append(40)
numbers.remove(20)

print(numbers)
```

Output:

```text
[10, 30, 40]
```

Important operations:

| Operation | Purpose |
| --- | --- |
| `append(x)` | Add an element |
| `extend(iterable)` | Add multiple elements |
| `insert(i, x)` | Insert at an index |
| `remove(x)` | Remove first matching value |
| `pop(i)` | Remove and return an element |
| `sort()` | Sort the list in place |
| `reverse()` | Reverse the list in place |

## 3. Tuple

**What?**

An ordered, immutable collection that allows duplicates.

**Why?**

Use tuples when the collection should not be structurally modified.

**How?**

```python
coordinates = (10, 20)

x = coordinates[0]
y = coordinates[1]
```

A tuple cannot have its elements reassigned.

Important distinction:

```python
data = ([1, 2], 3)

data[0].append(4)

print(data)
```

Output:

```text
([1, 2, 4], 3)
```

The tuple is immutable, but the list inside it is mutable.

## 4. Set

**What?**

An unordered collection of unique hashable elements.

**Why?**

- Removes duplicates.
- Supports efficient membership testing.
- Supports mathematical set operations.

**How?**

```python
numbers = {1, 2, 2, 3}

print(numbers)
```

Output:

```text
{1, 2, 3}
```

Important operations:

```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)  # Union
print(a & b)  # Intersection
print(a - b)  # Difference
print(a ^ b)  # Symmetric difference
```

## 5. Dictionary

**What?**

A mutable collection that stores data as key-value pairs.

**Why?**

Useful when data needs to be accessed using meaningful keys instead of numeric indexes.

**How?**

```python
user = {
    "name": "ABC",
    "age": 21,
    "role": "Student"
}

print(user["name"])

user["age"] = 22
user["city"] = "Hubballi"
```

Important operations:

| Operation | Purpose |
| --- | --- |
| `dict[key]` | Access value |
| `get(key)` | Safely retrieve value |
| `keys()` | Get all keys |
| `values()` | Get all values |
| `items()` | Get key-value pairs |
| `update()` | Update dictionary |
| `pop(key)` | Remove and return value |

## 6. Mutable vs Immutable Data Types

**What?**

- Mutable objects can be modified after creation.
- Immutable objects cannot be modified after creation.

| Mutable | Immutable |
| --- | --- |
| `list` | `int` |
| `dict` | `float` |
| `set` | `bool` |
| `bytearray` | `str` |
|  | `tuple` |
|  | `frozenset` |
|  | `bytes` |

**Why does it matter?**

Mutability affects:

- Function arguments.
- Object references.
- Shared state.
- Unexpected modifications.
- Memory and program behaviour.

Example:

```python
a = [1, 2]
b = a

b.append(3)

print(a)
```

Output:

```text
[1, 2, 3]
```

Both variables reference the same list object.

---

# M0.3 — Type Hints and Pydantic Models

## 1. What are Type Hints?

**What?**

Type hints specify the expected data types of variables, function parameters and return values.

**Why?**

- Improves code readability.
- Helps IDEs provide autocomplete.
- Helps static type checkers identify possible errors.
- Makes function interfaces clearer.

**How?**

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

Here:

- `price: float` indicates the expected type.
- `quantity: int` indicates the expected type.
- `-> float` indicates the expected return type.

Important: Python does not automatically enforce ordinary type hints at runtime.

## 2. Common Type Hints

```python
name: str = "Shashank"
age: int = 21
price: float = 99.5
is_active: bool = True
```

### Collections

```python
numbers: list[int] = [1, 2, 3]

user: dict[str, str] = {
    "name": "Shashank"
}

coordinates: tuple[int, int] = (10, 20)

unique_ids: set[int] = {1, 2, 3}
```

### Optional Values

```python
def find_user(user_id: int) -> str | None:
    if user_id == 1:
        return "Shashank"

    return None
```

`str | None` means the function may return either a string or `None`.

## 3. What is Pydantic?

**What?**

Pydantic is a Python library used for data validation and parsing based on Python type annotations.

**Why?**

Type hints alone do not validate incoming data at runtime.

Pydantic helps validate external data such as:

- API requests.
- Configuration values.
- JSON payloads.
- Database-related input data.

**How?**

Installation:

```bash
uv add pydantic
```

Example:

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    email: str

user = User(
    name="Shashank",
    age="21",
    email="test@example.com"
)

print(user.age)
```

Pydantic validates and parses the input. In this example, the string `"21"` can be converted into the integer `21`.

Invalid values produce a `ValidationError`.

### Pydantic vs Type Hints

| Type Hints | Pydantic |
| --- | --- |
| Describe expected types | Validate and parse data at runtime |
| Built into Python | External library |
| No automatic runtime validation | Runtime validation |
| Helps communicate interfaces | Helps enforce data structure requirements |

---

# M0.4 — Mutability, Scope, Closures and Decorators

## 1. Mutability and Object References

**What?**

Variables in Python refer to objects in memory. Assigning one variable to another does not necessarily create a copy.

**Why?**

Understanding references helps prevent accidental changes to shared objects.

Example:

```python
a = [10, 20]
b = a

b.append(30)

print(a)
```

Output:

```text
[10, 20, 30]
```

Both variables refer to the same object.

### Copying

```python
a = [10, 20]

b = a.copy()
b.append(30)

print(a)  # [10, 20]
print(b)  # [10, 20, 30]
```

A shallow copy creates a new outer object but still shares nested objects.

For deeply nested mutable structures, `copy.deepcopy()` may be necessary.

## 2. Python Scope — LEGB Rule

**What?**

Python uses the LEGB rule to resolve variable names.

| Scope | Meaning |
| --- | --- |
| Local | Current function |
| Enclosing | Outer function |
| Global | Module level |
| Built-in | Python built-in names |

**Why?**

Understanding scope helps prevent naming conflicts and unexpected variable behaviour.

**How?**

```python
x = 10

def outer():
    x = 20

    def inner():
        print(x)

    inner()

outer()
```

Output:

```text
20
```

Python finds `x` in the enclosing scope.

### `global` and `nonlocal`

`global` refers to a module-level variable.

```python
count = 0

def increment():
    global count
    count += 1
```

`nonlocal` refers to a variable in the nearest enclosing function scope.

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    print(count)

outer()
```

Output:

```text
1
```

Important:

- Reading an enclosing variable does not require `nonlocal`.
- Rebinding it requires `nonlocal`.
- Mutating an existing mutable object does not normally require `nonlocal`.

## 3. Closures

**What?**

A closure is an inner function that retains access to variables from its enclosing function, even after the outer function has finished executing.

**Why?**

Closures are useful for:

- Maintaining state.
- Creating function factories.
- Implementing decorators.
- Encapsulating data without using a class.

**How?**

```python
def multiplier(factor):

    def multiply(number):
        return number * factor

    return multiply

double = multiplier(2)

print(double(5))
```

Output:

```text
10
```

The inner function remembers the enclosing variable `factor`.

## 4. Decorators

**What?**

A decorator is a function that takes another function and extends or modifies its behaviour without directly changing its original implementation.

**Why?**

Useful for:

- Logging.
- Authentication.
- Timing execution.
- Validation.
- Caching.

**How?**

```python
from functools import wraps

def log_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function started")

        result = func(*args, **kwargs)

        print("Function finished")

        return result

    return wrapper

@log_execution
def add(a, b):
    return a + b

print(add(10, 20))
```

Output:

```text
Function started
Function finished
30
```

### What happens internally?

```python
@log_execution
def add(a, b):
    return a + b
```

Is equivalent to:

```python
def add(a, b):
    return a + b

add = log_execution(add)
```

### Important concepts

| Concept | Purpose |
| --- | --- |
| `*args` | Accepts arbitrary positional arguments |
| `**kwargs` | Accepts arbitrary keyword arguments |
| `wrapper` | Wraps the original function |
| `functools.wraps` | Preserves original function metadata |
| `return func(*args, **kwargs)` | Calls original function and returns its result |

---

# M0.5 — File I/O and JSON

## 1. What is File I/O?

**What?**

File I/O means reading data from files and writing data to files.

I/O stands for Input/Output.

**Why?**

Applications need persistent storage for:

- Configuration.
- Logs.
- User data.
- Reports.
- JSON documents.
- Training metadata.

## 2. Pathlib

**What?**

`pathlib` is a Python module that provides an object-oriented way to work with filesystem paths.

**Why?**

It makes path operations cleaner and more portable across operating systems.

**How?**

```python
from pathlib import Path

file_path = Path("data") / "users.json"

print(file_path.name)
print(file_path.stem)
print(file_path.suffix)
print(file_path.parent)
```

Important methods:

| Method | Purpose |
| --- | --- |
| `exists()` | Checks whether a path exists |
| `is_file()` | Checks whether it is a file |
| `is_dir()` | Checks whether it is a directory |
| `mkdir()` | Creates a directory |
| `resolve()` | Returns an absolute path |
| `read_text()` | Reads text |
| `write_text()` | Writes text |

Example:

```python
folder = Path("data")
folder.mkdir(parents=True, exist_ok=True)
```

## 3. File Opening Modes

**What?**

File modes determine how a file is accessed.

| Mode | Purpose |
| --- | --- |
| `r` | Read |
| `w` | Write; creates or truncates the file |
| `a` | Append |
| `x` | Exclusive creation; fails if file exists |
| `r+` | Read and write without initially truncating |

Example:

```python
with open("data.txt", "w") as file:
    file.write("Hello Python")
```

Important:

- `w` truncates existing content immediately.
- `a` writes at the end.
- `r` requires the file to exist.
- `x` prevents accidental overwriting of an existing file.

## 4. Context Managers

**What?**

A context manager manages resources and ensures cleanup when execution leaves its block.

**Why?**

Files and other resources should be properly released even when exceptions occur.

**How?**

```python
with open("data.txt", "r") as file:
    content = file.read()
```

The file is automatically closed after the block.

## 5. File Cursor

A file object maintains a cursor representing the current position.

```python
with open("data.txt", "r") as file:

    print(file.tell())

    content = file.read()

    print(file.tell())

    file.seek(0)

    print(file.read())
```

| Method | Purpose |
| --- | --- |
| `tell()` | Returns current cursor position |
| `seek()` | Moves cursor |
| `truncate()` | Truncates file to a specified size |

`seek(offset, whence)`:

- `whence=0`: Beginning of file.
- `whence=1`: Current position.
- `whence=2`: End of file.

In text mode, arbitrary offset calculations have limitations. Offsets returned by `tell()` and `seek(0)` are safe common uses.

## 6. JSON

**What?**

JSON (JavaScript Object Notation) is a lightweight, text-based data-interchange format.

**Why?**

JSON is widely used for:

- API communication.
- Configuration files.
- Data exchange.
- Persistent structured storage.

### Python Dictionary vs JSON

| Feature | Python Dictionary | JSON |
| --- | --- | --- |
| Type | Python object | Text-based data format |
| Keys | Any hashable type | Strings only |
| Boolean | `True`, `False` | `true`, `false` |
| Null | `None` | `null` |
| Strings | Single or double quotes | Double quotes |
| Usage | Internal Python data representation | Data exchange and storage |

### JSON Functions

```python
import json
```

| Function | Input | Output |
| --- | --- | --- |
| `json.dump()` | Python object + file object | Writes JSON to a file |
| `json.load()` | File object | Python object |
| `json.dumps()` | Python object | JSON string |
| `json.loads()` | JSON string | Python object |

Example: Writing JSON.

```python
import json

user = {
    "name": "Shashank",
    "age": 21
}

with open("user.json", "w") as file:
    json.dump(user, file, indent=4)
```

Example: Reading JSON.

```python
with open("user.json", "r") as file:
    data = json.load(file)

print(data["name"])
```

---

# M0.6 — Exception Handling

## 1. What are Errors and Exceptions?

**What?**

An error is a general term for a problem in a program.

An exception is a Python object representing an abnormal condition that occurs during execution.

### Types of Errors

| Type | Meaning | Example |
| --- | --- | --- |
| Syntax Error | Invalid Python syntax | Missing colon |
| Runtime Exception | Failure during execution | `ZeroDivisionError` |
| Logical Error | Program runs but produces incorrect output | Using addition instead of multiplication for area |

Syntax errors are generally detected before normal execution. Runtime exceptions can be handled using `try-except`. Logical errors require debugging and testing.

## 2. How does exception handling work?

**What?**

Exception handling allows a program to respond to runtime failures without necessarily terminating the entire application.

**Why?**

- Prevents unexpected application termination.
- Provides meaningful error messages.
- Allows recovery from failures.
- Separates normal logic from error-handling logic.

**How?**

```python
try:
    number = int("hello")

except ValueError:
    print("Invalid number")

print("Program continues")
```

When an exception occurs:

1. Python stops executing the remaining statements inside the `try` block.
2. It searches for a matching `except`.
3. If a matching handler exists, it executes that handler.
4. Execution continues after the try-except structure.

## 3. Exception Objects

```python
try:
    int("hello")

except ValueError as e:
    print(type(e).__name__)
    print(str(e))
```

- `ValueError` is the exception class.
- `e` is the exception object.
- `str(e)` returns its error message.

## 4. Multiple Exceptions

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number

except ValueError:
    print("Enter a valid integer")

except ZeroDivisionError:
    print("Cannot divide by zero")
```

Multiple exception types can also be handled together:

```python
except (ValueError, ZeroDivisionError) as e:
    print(e)
```

### Exception Hierarchy

Parent exception classes can catch their subclasses.

For example:

- `ZeroDivisionError` is a subclass of `ArithmeticError`.
- `ValueError` and `TypeError` are subclasses of `Exception`.

Specific exceptions should be handled before general exceptions.

Avoid using `BaseException` for normal application error handling.

## 5. Else and Finally

### `else`

Executes only when no exception occurs in the `try` block.

```python
try:
    number = int("100")

except ValueError:
    print("Invalid input")

else:
    print("Conversion successful")
```

### `finally`

Normally executes whether an exception occurs or not.

```python
try:
    file = open("data.txt")

except FileNotFoundError:
    print("File not found")

finally:
    print("Execution completed")
```

Use `finally` for cleanup when necessary. For files, `with open()` is usually preferable.

Be careful with `return`, `break` and `continue` inside `finally`, because they can override earlier control flow.

## 6. Raising Exceptions

**What?**

`raise` explicitly triggers an exception.

**Why?**

Useful when an application detects an invalid condition or violated business rule.

**How?**

```python
def withdraw(balance, amount):

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount
```

The function raises the exception and lets the caller decide how to handle it.

### Re-raising

A bare `raise` inside an exception handler re-raises the currently handled exception.

```python
try:
    int("hello")

except ValueError:
    print("Logging error")
    raise
```

This preserves the original traceback.

## 7. Exception Chaining

**What?**

Exception chaining connects a newly raised exception to the original exception that caused it.

**Why?**

Useful when translating low-level technical exceptions into meaningful application-level exceptions without losing the original cause.

### Implicit Chaining

```python
try:
    int("hello")

except ValueError:
    raise RuntimeError("Conversion failed")
```

Python automatically associates the previous exception with the new exception through `__context__`.

### Explicit Chaining

```python
try:
    int("hello")

except ValueError as e:
    raise RuntimeError("Conversion failed") from e
```

Here, the original exception is explicitly identified as the cause through `__cause__`.

### Suppressing Exception Context

```python
raise RuntimeError("Invalid input") from None
```

This suppresses the previous exception context in the displayed traceback.

Use carefully because it can hide useful debugging information.

### Implicit vs Explicit

| Feature | Implicit Chaining | Explicit Chaining |
| --- | --- | --- |
| Syntax | `raise NewError()` | `raise NewError() from e` |
| Link | `__context__` | `__cause__` |
| Who establishes it? | Python automatically | Programmer explicitly |
| Meaning | New exception occurred while handling another | Previous exception is the explicit cause |

## 8. Custom Exceptions

**What?**

Custom exceptions are application-specific exception classes created by developers.

**Why?**

Built-in exceptions describe general technical failures. Custom exceptions express domain-specific application problems.

**How?**

```python
class InsufficientBalanceError(Exception):
    pass
```

Usage:

```python
def withdraw(balance, amount):

    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance")

    return balance - amount

try:
    withdraw(1000, 2000)

except InsufficientBalanceError as e:
    print(e)
```

Common examples:

- `UserNotFoundError`
- `InsufficientBalanceError`
- `ConfigLoadError`
- `ModelLoadError`
- `APIRequestError`

Custom exceptions should generally inherit from `Exception`, not directly from `BaseException`.

## 9. Exception Propagation

**What?**

Exception propagation means an unhandled exception travels up the function call stack until a matching exception handler is found.

**Why?**

A function does not need to handle an exception if its caller is better positioned to handle it.

**How?**

```python
def read_data():
    return int("hello")

def process_data():
    return read_data()

def main():
    try:
        process_data()

    except ValueError as e:
        print("Error handled:", e)

main()
```

Flow:

```text
main()
  |
  v
process_data()
  |
  v
read_data()
  |
  v
ValueError
  |
  v
Propagates back to main()
  |
  v
Handled by except ValueError
```

This supports separation of responsibilities.

## 10. Exception Handling Best Practices

| Best Practice | Reason |
| --- | --- |
| Catch specific exceptions | Prevents handling unrelated or unexpected errors. |
| Avoid `except: pass` | Prevents errors from being silently ignored. |
| Keep `try` blocks narrow | Makes it easier to identify which operation caused the exception. |
| Do not catch exceptions unnecessarily | Allows exceptions to propagate to the appropriate handler. |
| Use `raise` to re-raise exceptions | Preserves the original traceback. |
| Use `raise ... from e` | Preserves the original exception as the explicit cause. |
| Use `with` statements | Ensures resources such as files are properly closed. |
| Use `logging.exception()` | Records the error message along with the traceback. |

### Logging Exceptions

```python
import logging

logging.basicConfig(level=logging.ERROR)

try:
    int("hello")

except ValueError:
    logging.exception("Failed to convert input")
```

`logging.exception()` should be called inside an exception handler to include the traceback.

---

# M0.7 — Environment Variables and Configuration

## 1. What is Configuration?

**What?**

Configuration refers to values that control how an application behaves.

Examples:

- API keys.
- Database URLs.
- Model names.
- API endpoints.
- Debug settings.
- Port numbers.

**Why?**

Applications may run in different environments with different requirements.

For example, development and production may use different database credentials.

Configuration should be separated from application logic.

## 2. Hardcoding Configuration

Bad practice:

```python
API_KEY = "secret-key"
MODEL = "deepseek-chat"
```

Problems:

- Security risks.
- Difficult to change settings.
- Environment-specific configuration becomes inconvenient.
- Secrets may accidentally be committed to GitHub.

## 3. Environment Variables

**What?**

Environment variables are key-value pairs available to a running process through its environment.

**Why?**

They allow applications to read configuration without hardcoding it into source code.

**How?**

Using Python's `os` module:

```python
import os

api_key = os.getenv("API_KEY")
model = os.getenv("MODEL", "deepseek-chat")
```

### `os.environ` vs `os.getenv()`

| Feature | `os.environ` | `os.getenv()` |
| --- | --- | --- |
| Access | Dictionary-like | Function call |
| Missing variable | `KeyError` with direct indexing | Returns `None` |
| Default | Use `.get()` | Pass default as second argument |
| Best suited for | Required variables | Optional variables |

Example:

```python
api_key = os.environ["API_KEY"]
```

If `API_KEY` does not exist, it raises `KeyError`.

```python
model = os.getenv("MODEL", "deepseek-chat")
```

If `MODEL` does not exist, it returns the default.

## 4. Setting Environment Variables

### PowerShell

```powershell
$env:API_KEY = "your_api_key"
$env:MODEL = "deepseek-chat"
```

These values are available in the current PowerShell session and processes started from it.

### Python

```python
import os

os.environ["API_KEY"] = "your_api_key"
```

This modifies the environment of the current Python process and its child processes.

### Permanent Variables

Windows allows user-level and system-level environment variables through Environment Variables settings.

## 5. What is a `.env` File?

**What?**

A `.env` file is a text file that stores environment configuration in `KEY=VALUE` format.

**Why?**

It provides a convenient way to manage project-specific configuration.

**How?**

Example `.env`:

```dotenv
API_KEY=your_api_key
MODEL=deepseek-chat
BASE_URL=https://api.deepseek.com
DEBUG=true
```

Python does not automatically read `.env` files.

We use `python-dotenv`.

Installation:

```bash
uv add python-dotenv
```

Usage:

```python
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")
model = os.getenv("MODEL")
```

`load_dotenv()` reads the `.env` file and loads its values into the process environment.

## 6. `.gitignore` and `.env.example`

Actual `.env` files may contain sensitive credentials.

They should not be committed to GitHub.

Example `.gitignore`:

```gitignore
.env
.env.*
!.env.example
.venv/
__pycache__/
*.pyc
```

Example `.env.example`:

```dotenv
API_KEY=
MODEL=deepseek-chat
BASE_URL=https://api.deepseek.com
DEBUG=false
```

`.env.example` documents the required configuration without exposing actual secrets.

## 7. Pydantic Settings

**What?**

Pydantic Settings provides structured configuration management using Python classes.

**Why?**

- Centralizes configuration.
- Validates data types.
- Supports default values.
- Detects missing required variables.
- Supports `.env` files.

**How?**

Installation:

```bash
uv add pydantic-settings
```

Example:

```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    api_key: str
    model: str = "deepseek-chat"
    base_url: str
    debug: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
```

Usage:

```python
print(settings.model)
print(settings.debug)
```

### Understanding the fields

| Code | Purpose |
| --- | --- |
| `BaseSettings` | Creates a settings class |
| `api_key: str` | Required string field |
| `model: str = "deepseek-chat"` | Field with a default |
| `debug: bool = False` | Boolean field with a default |
| `SettingsConfigDict` | Defines settings configuration |
| `env_file=".env"` | Reads the `.env` file |
| `Settings()` | Loads and validates settings |

Pydantic Settings parses compatible values into the declared types.

For example, `DEBUG=true` can become the Python Boolean `True`.

A missing required field causes a `ValidationError`.

## 8. Development vs Production Configuration

| Configuration | Development | Production |
| --- | --- | --- |
| Debug | Usually enabled | Disabled |
| Database | Local database | Production database |
| API credentials | Development credentials | Production credentials |
| Error details | Detailed | Restricted |
| Logging | Debug level | Appropriate production level |

The same settings class can be used with different environment variables in different environments.

Production secrets should be supplied through secure deployment configuration or a secrets manager where appropriate.

---

# M0.8 — Dependency Management Using `uv`

## 1. What are Dependencies?

**What?**

Dependencies are external packages and libraries required by a Python project.

Examples:

- FastAPI.
- Pydantic.
- Pandas.
- NumPy.
- SQLAlchemy.
- LangChain.

**Why?**

Modern applications depend on external libraries rather than implementing everything from scratch.

These dependencies must be installed and maintained consistently.

## 2. What is a Virtual Environment?

**What?**

A virtual environment is an isolated Python environment for a project.

**Why?**

Different projects may require different package versions.

Example:

```text
Project A:
    FastAPI
    Pydantic
    LangChain

Project B:
    Pandas
    NumPy
    Scikit-learn
```

Without isolation, packages installed for one project may affect another project.

**How?**

Traditional creation:

```bash
python -m venv .venv
```

Windows activation:

```powershell
.venv\Scripts\Activate.ps1
```

### Important Virtual Environment Files

```text
.venv/
├── Scripts/
│   ├── python.exe
│   ├── pip.exe
│   └── Activate.ps1
│
├── Lib/
│   └── site-packages/
│
└── pyvenv.cfg
```

| Component | Purpose |
| --- | --- |
| `python.exe` | Python interpreter |
| `pip.exe` | Package installation command |
| `site-packages/` | Installed packages |
| `Activate.ps1` | Activates the environment |
| `pyvenv.cfg` | Virtual environment configuration |

Python imports installed packages from appropriate locations such as the environment's `site-packages` directory.

## 3. What is `uv`?

**What?**

`uv` is a fast Python package and project manager.

It can manage:

- Python project initialization.
- Virtual environments.
- Dependency installation.
- Dependency resolution.
- Lockfiles.
- Python versions.
- Project execution.

**Why?**

Traditional Python workflows often use several separate tools:

- `venv` for environments.
- `pip` for package installation.
- `requirements.txt` for dependency lists.
- Additional tools for locking and project management.

`uv` brings many of these operations into one workflow.

Installation:

```bash
pip install uv
```

Check version:

```bash
uv --version
```

## 4. Dependency Version Conflicts

**What?**

A dependency conflict occurs when two or more packages require incompatible versions of a shared dependency.

Example:

```text
Package A requires:
    numpy < 2.0

Package B requires:
    numpy >= 2.0
```

There is no NumPy version satisfying both requirements.

**Why is this important?**

A package may work independently but fail when combined with another package that has incompatible requirements.

**How does `uv` help?**

`uv` uses dependency resolution to find compatible versions.

- If compatible versions exist, it resolves them.
- If no valid combination exists, it reports a resolution failure.

Important distinction:

`venv` isolates packages between projects. It does not resolve compatibility conflicts between packages.

`uv` performs dependency resolution.

## 5. `pyproject.toml`

**What?**

`pyproject.toml` is a standardized Python project configuration file.

It can contain:

- Project metadata.
- Python version requirements.
- Dependencies.
- Build-system configuration.
- Tool configurations.

Example:

```toml
[project]
name = "ai-project"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
authors = [
    { name = "Shashank260", email = "example@gmail.com" }
]
requires-python = ">=3.11"
dependencies = [
    "fastapi>=0.168.3",
]

[project.scripts]
ai-project = "ai_project:main"

[build-system]
requires = ["uv_build>=0.14.0,<0.15.0"]
build-backend = "uv_build"
```

It declares the project's direct dependency requirements.

## 6. `uv.lock`

**What?**

`uv.lock` is a lockfile that records the exact resolved dependency versions and relevant package information.

**Why?**

Different developers should be able to reproduce the same dependency resolution.

Example:

```text
pyproject.toml:
    fastapi >= 0.115
```

This permits multiple FastAPI versions.

The lockfile records the particular resolved version and other required dependencies.

It also contains package source and integrity information such as hashes.

The lockfile is machine-readable. Developers generally do not need to edit it manually.

## 7. Important `uv` Commands

| Command | Purpose |
| --- | --- |
| `uv init` | Initialize a Python project |
| `uv venv` | Create a virtual environment |
| `uv add package` | Add and install a dependency |
| `uv remove package` | Remove a dependency |
| `uv sync` | Synchronize the environment with project dependencies and lockfile |
| `uv lock` | Resolve dependencies and update the lockfile |
| `uv run file.py` | Run a Python script in the project environment |
| `uv tree` | Display dependency tree |
| `uv python list` | List available Python versions |

Example workflow:

```bash
mkdir ai_project
cd ai_project

uv init

uv add fastapi
uv add uvicorn
uv add pydantic-settings

uv tree

uv run main.py
```

## 8. Why Shouldn't We Push `.venv` to GitHub?

**What?**

`.venv` is a local virtual environment containing an interpreter reference, installed packages and environment-specific files.

**Why?**

1. It can be large.
2. It may contain OS-specific files.
3. It may contain machine-specific paths.
4. It is unnecessary because the environment can be recreated.

Example:

Windows:

```text
.venv/Scripts/python.exe
```

Linux:

```text
.venv/bin/python
```

They have different directory structures.

Instead, commit:

- `pyproject.toml`
- `uv.lock`

Other developers can run:

```bash
git clone <repository>
uv sync
```

This creates or synchronizes their own environment using the project's dependency information.

### Key Distinction

| Component | Responsibility |
| --- | --- |
| Git | Tracks source code versions |
| `pyproject.toml` | Declares project dependencies |
| `uv.lock` | Records resolved dependency versions |
| `uv sync` | Synchronizes the environment |
| `.venv` | Contains the local project environment |
| `uv` | Manages the overall project and dependency workflow |

This is called **Reproducible Environment Management**.

---

# M0.9 — Python Modules, Packages and Project Structure

## 1. What is a Module?

**What?**

A Python module is a Python file (`.py`) containing functions, classes, variables or executable statements.

**Why?**

- Organizes code.
- Encourages reuse.
- Avoids writing everything in one file.
- Makes maintenance easier.

**How?**

Project structure:

```text
project/
├── main.py
└── calculator.py
```

`calculator.py`:

```python
def add(a, b):
    return a + b
```

`main.py`:

```python
from calculator import add

print(add(10, 20))
```

## 2. What is a Package?

**What?**

A package organizes related Python modules into a directory structure.

**Why?**

As applications grow, related modules need to be grouped logically.

**How?**

```text
project/
│
├── main.py
│
└── utils/
    ├── __init__.py
    ├── calculator.py
    └── validators.py
```

Import:

```python
from utils.calculator import add
```

A regular Python package commonly contains an `__init__.py` file.

Modern Python also supports namespace packages without `__init__.py`.

## 3. What is `__init__.py`?

**What?**

`__init__.py` is a special Python file used for package initialization and exposing package-level objects.

**Why?**

- Helps define a regular Python package.
- Allows package initialization code.
- Allows selected functions and classes to be exposed through the package interface.

**How?**

Structure:

```text
services/
├── __init__.py
└── llm_service.py
```

`llm_service.py`:

```python
def generate_response():
    return "Hello from LLM"
```

`__init__.py`:

```python
from .llm_service import generate_response
```

Now this import works:

```python
from services import generate_response
```

Without that re-export, the usual import is:

```python
from services.llm_service import generate_response
```

When `services` is imported, Python executes its `__init__.py`. The function becomes available through the `services` package namespace.

## 4. Absolute vs Relative Imports

### Absolute Import

```python
from ai_project.services.llm_service import generate_response
```

Uses the full package path.

### Relative Import

```python
from .llm_service import generate_response
```

Uses a path relative to the current package.

| Absolute Import | Relative Import |
| --- | --- |
| Uses the full package path | Uses the current package as reference |
| Explicit and clear | Useful for internal package imports |
| Often easier to understand in larger projects | Can make internal refactoring convenient |

## 5. Why Use a `src/` Directory?

**What?**

The `src/` layout places application source code inside a dedicated source directory.

**Why?**

- Separates application code from project configuration.
- Prevents accidental imports directly from the repository root.
- Helps identify package installation problems.
- Encourages proper package installation and testing.

**How?**

Without `src/`:

```text
project/
├── main.py
├── config.py
├── services/
└── pyproject.toml
```

With `src/`:

```text
project/
├── src/
│   └── ai_project/
│       ├── __init__.py
│       ├── main.py
│       └── services/
│           ├── __init__.py
│           └── llm_service.py
│
├── tests/
├── pyproject.toml
└── README.md
```

The `src/` directory is a conventional directory name, not a Python keyword.

With a `src/` layout, the application package normally needs to be installed into the environment before it can be imported from outside the source directory.

For a `uv` project configured with a source layout, `uv sync` can install the project in editable mode by default.

## 6. Understanding a Practical AI Backend Structure

Example:

```text
ai_project/
│
├── .venv/
├── .env
├── .env.example
├── .gitignore
│
├── pyproject.toml
├── uv.lock
├── README.md
│
├── src/
│   └── ai_project/
│       ├── __init__.py
│       ├── main.py
│       ├── config.py
│       │
│       ├── api/
│       │   ├── __init__.py
│       │   └── routes.py
│       │
│       ├── services/
│       │   ├── __init__.py
│       │   └── llm_service.py
│       │
│       ├── database/
│       │   ├── __init__.py
│       │   └── connection.py
│       │
│       └── schemas/
│           ├── __init__.py
│           └── request.py
│
└── tests/
```

### Responsibilities

| File / Directory | Responsibility |
| --- | --- |
| `main.py` | Application entry point |
| `config.py` | Configuration management |
| `api/` | API routes and HTTP request handling |
| `services/` | Application and business logic |
| `database/` | Database connection and operations |
| `schemas/` | Pydantic models and data validation |
| `tests/` | Automated tests |
| `pyproject.toml` | Project metadata and dependencies |
| `uv.lock` | Resolved dependency versions |
| `.env` | Local environment variables |
| `README.md` | Project documentation |

### Application Flow

```text
Client
  |
  v
API Layer
  |
  v
Service Layer
  |
  v
Database / External LLM API
  |
  v
Service Layer
  |
  v
API Response
  |
  v
Client
```

The API layer handles HTTP communication, while the service layer handles application logic.

This separation makes the application easier to test, maintain and extend.

---

# Final Revision — Important Concepts

| Concept | Main Purpose |
| --- | --- |
| Clean Code | Readability and maintainability |
| Data Structures | Organizing and accessing data |
| Type Hints | Communicating expected types |
| Pydantic | Runtime data validation and parsing |
| Mutability | Understanding object modification |
| LEGB | Understanding variable scope |
| Closures | Retaining enclosing function state |
| Decorators | Extending function behaviour |
| Pathlib | Portable filesystem operations |
| Context Managers | Resource management |
| JSON | Structured data exchange |
| Exception Handling | Managing runtime failures |
| Exception Chaining | Preserving original error causes |
| Custom Exceptions | Representing application-specific failures |
| Environment Variables | External configuration |
| `.env` | Project-specific configuration storage |
| Pydantic Settings | Structured configuration validation |
| `uv` | Python project and dependency management |
| `pyproject.toml` | Project configuration and dependency declarations |
| `uv.lock` | Reproducible dependency resolution |
| Modules | Organizing code into files |
| Packages | Grouping related modules |
| `__init__.py` | Package initialization and exports |
| `src/` Layout | Separating source code from project root |
