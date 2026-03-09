from src.calculator import add, divide

def test_add_with_fixture(sample_numbers):
    assert add(sample_numbers["a"], sample_numbers["b"]) == 15

def test_divide_with_fixture(sample_numbers):
    assert divide(sample_numbers["a"], sample_numbers["b"]) == 2