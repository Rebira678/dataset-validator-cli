from src.validator import (
    validate_schema,
    check_missing,
    check_duplicates,
    check_numeric_range,
)



def test_validate_schema_valid():
    data = [{"id": "1", "name": "Alice", "age": "25"}]
    result = validate_schema(data, ["id", "name", "age"])
    assert result["valid"] is True


def test_validate_schema_missing_column():
    data = [{"id": "1", "name": "Alice"}]
    result = validate_schema(data, ["id", "name", "age"])
    assert result["valid"] is False
    assert "age" in result["missing_columns"]


def test_check_missing():
    data = [{"id": "1", "name": "", "age": "25"}]
    assert check_missing(data) == 1


def test_check_duplicates():
    row = {"id": "1", "name": "Alice", "age": "25"}
    data = [row, row]
    assert check_duplicates(data) == 1


def test_numeric_range():
    data = [{"age": "150"}]
    assert check_numeric_range(data, "age", 0, 120) == 1


def test_strict_mode_exit():
    import subprocess
    result = subprocess.run(
        ["python", "src/cli.py", "tests/sample_bad.csv", "--strict"]
    )
    assert result.returncode == 1