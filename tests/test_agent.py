from app.tools import calculator


def test_calculator_basic_arithmetic():
    assert calculator("10 + 5") == "15.0"
    assert calculator("100 * 0.17") == "17.0"
    assert calculator("2 ** 3") == "8.0"


def test_calculator_invalid_syntax():
    result = calculator("import os; os.system('ls')")
    assert "Error" in result
