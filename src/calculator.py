from datetime import datetime

def add(a: int, b: int) -> int:
    return a + b

def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def get_current_hour() -> int:
    # We'll mock datetime in tests to keep results stable
    return datetime.now().hour