import re

def validate_data(data: dict, schema: dict) -> bool:
    """
    Validates a data dictionary against a schema.

    Args:
        data (dict): The input data to validate.
        schema (dict): Validation rules defining expected keys, types, and constraints.

    Returns:
        bool: True if the data is valid.

    Raises:
        ValueError: If the validation fails (missing fields, wrong type, or invalid constraints).
        TypeError: If the arguments are not dictionaries.
    """
    if not isinstance(data, dict):
        raise TypeError("The 'data' argument must be a dictionary.")
    if not isinstance(schema, dict):
        raise TypeError("The 'schema' argument must be a dictionary.")

    for field, rules in schema.items():
        # 1. Required check
        is_required = rules.get("required", False)
        if field not in data:
            if is_required:
                raise ValueError(f"Missing required field: {field}")
            continue

        value = data[field]

        # 2. Null check for required field
        if value is None:
            if is_required:
                raise ValueError(f"Field {field} cannot be null")
            continue

        # 3. Type check
        expected_type = rules.get("type")
        if expected_type and not isinstance(value, expected_type):
            raise ValueError(f"Field {field} expects type {expected_type.__name__}, got {type(value).__name__}")

        # 4. String constraints
        if expected_type is str and isinstance(value, str):
            min_length = rules.get("min_length")
            if min_length is not None and len(value) < min_length:
                raise ValueError(f"Field {field} length is too short")

            regex_pattern = rules.get("regex")
            if regex_pattern and not re.match(regex_pattern, value):
                raise ValueError(f"Field {field} does not match pattern")

            choices = rules.get("choices")
            if choices is not None and value not in choices:
                raise ValueError(f"Field {field} value not in allowed choices")

        # 5. Numeric constraints
        if expected_type in (int, float) and isinstance(value, (int, float)):
            min_value = rules.get("min_value")
            if min_value is not None and value < min_value:
                raise ValueError(f"Field {field} value is below min_value")

            max_value = rules.get("max_value")
            if max_value is not None and value > max_value:
                raise ValueError(f"Field {field} value is above max_value")

    return True

