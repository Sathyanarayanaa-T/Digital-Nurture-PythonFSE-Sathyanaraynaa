import pytest
import re
from Module4_UnitTesting.validator import validate_data

@pytest.fixture
def baseline_schema():
    """
    Pytest fixture that provides a baseline configuration schema for validation.
    Sets up validation rules for testing user profile registration.
    """
    return {
        "username": {"type": str, "required": True, "min_length": 3},
        "email": {"type": str, "required": True, "regex": r"^[^@]+@[^@]+\.[^@]+$"},
        "age": {"type": int, "required": False, "min_value": 0, "max_value": 120},
        "role": {"type": str, "required": False, "choices": ["admin", "user", "guest"]}
    }

# --- HAPPY PATH SCENARIOS ---

def test_validate_data_happy_path_all_fields_valid(baseline_schema):
    """Test 1: Happy path with all fields fully populated and valid."""
    data = {
        "username": "alice",
        "email": "alice@example.com",
        "age": 30,
        "role": "user"
    }
    assert validate_data(data, baseline_schema) is True

def test_validate_data_happy_path_only_required_fields(baseline_schema):
    """Test 2: Happy path with only the mandatory fields provided."""
    data = {
        "username": "bob",
        "email": "bob@example.org"
    }
    assert validate_data(data, baseline_schema) is True

def test_validate_data_happy_path_optional_field_omitted(baseline_schema):
    """Test 3: Happy path where one optional field (role) is provided, and the other (age) is omitted."""
    data = {
        "username": "charlie",
        "email": "charlie@example.net",
        "role": "guest"
    }
    assert validate_data(data, baseline_schema) is True


# --- EDGE CASES: MISSING & NULL VALUES ---

def test_validate_data_missing_required_field(baseline_schema):
    """Test 4: Edge case - missing a required field ('username') should raise ValueError."""
    data = {
        "email": "missing_user@example.com"
    }
    with pytest.raises(ValueError) as excinfo:
        validate_data(data, baseline_schema)
    assert "missing required field" in str(excinfo.value).lower()

def test_validate_data_null_value_for_required_field(baseline_schema):
    """Test 5: Edge case - a required field ('email') is explicitly None, which should raise ValueError."""
    data = {
        "username": "david",
        "email": None
    }
    with pytest.raises(ValueError) as excinfo:
        validate_data(data, baseline_schema)
    assert "cannot be null" in str(excinfo.value).lower() or "type" in str(excinfo.value).lower()


# --- EDGE CASES: TYPE MISMATCH ---

def test_validate_data_type_mismatch_string_expected(baseline_schema):
    """Test 6: Edge case - field ('username') receives an integer instead of a string, raising ValueError."""
    data = {
        "username": 12345,  # Invalid type: expected str
        "email": "num_user@example.com"
    }
    with pytest.raises(ValueError) as excinfo:
        validate_data(data, baseline_schema)
    assert "type" in str(excinfo.value).lower()


# --- EDGE CASES: CONSTRAINT VIOLATIONS ---

def test_validate_data_string_min_length_violation(baseline_schema):
    """Test 7: Edge case - string field ('username') violates min_length constraint, raising ValueError."""
    data = {
        "username": "jo",  # Too short (min_length is 3)
        "email": "jo@example.com"
    }
    with pytest.raises(ValueError) as excinfo:
        validate_data(data, baseline_schema)
    assert "length" in str(excinfo.value).lower() or "short" in str(excinfo.value).lower()

def test_validate_data_regex_pattern_violation(baseline_schema):
    """Test 8: Edge case - string field ('email') does not match regular expression pattern, raising ValueError."""
    data = {
        "username": "invalid_email_user",
        "email": "plain_text_no_at_sign"  # Invalid pattern
    }
    with pytest.raises(ValueError) as excinfo:
        validate_data(data, baseline_schema)
    assert "pattern" in str(excinfo.value).lower() or "regex" in str(excinfo.value).lower() or "email" in str(excinfo.value).lower()

def test_validate_data_numeric_range_violation_under_min(baseline_schema):
    """Test 9: Edge case - numeric field ('age') violates min_value limit (negative age), raising ValueError."""
    data = {
        "username": "young_user",
        "email": "young@example.com",
        "age": -5  # Invalid range (min_value is 0)
    }
    with pytest.raises(ValueError) as excinfo:
        validate_data(data, baseline_schema)
    assert "min" in str(excinfo.value).lower() or "range" in str(excinfo.value).lower() or "value" in str(excinfo.value).lower()

def test_validate_data_choices_violation(baseline_schema):
    """Test 10: Edge case - string field ('role') has a value not in defined choices list, raising ValueError."""
    data = {
        "username": "hacker",
        "email": "hacker@example.com",
        "role": "superuser"  # Not a valid choice
    }
    with pytest.raises(ValueError) as excinfo:
        validate_data(data, baseline_schema)
    assert "choice" in str(excinfo.value).lower() or "role" in str(excinfo.value).lower() or "allowed" in str(excinfo.value).lower()


# --- EDGE CASES: INVALID ARGUMENTS ---

def test_validate_data_invalid_data_argument_type(baseline_schema):
    """Test 11: Edge case - non-dictionary passed as data input should raise TypeError."""
    with pytest.raises(TypeError) as excinfo:
        validate_data("not-a-dict", baseline_schema)
    assert "data" in str(excinfo.value).lower() or "dictionary" in str(excinfo.value).lower()
