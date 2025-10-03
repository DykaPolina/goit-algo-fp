"""
Validation utilities for CLI application.
"""

from typing import Any, List, Union
from pathlib import Path

from ..core.exceptions import ValidationError


def validate_input(value: Any, required: bool = True, min_length: int = 0) -> str:
    """
    Validate input value.
    
    Args:
        value: Value to validate
        required: Whether the value is required
        min_length: Minimum length for string values
        
    Returns:
        str: Validated string value
        
    Raises:
        ValidationError: If validation fails
    """
    if value is None:
        if required:
            raise ValidationError("Value is required")
        return ""
    
    str_value = str(value).strip()
    
    if required and not str_value:
        raise ValidationError("Value cannot be empty")
    
    if len(str_value) < min_length:
        raise ValidationError(f"Value must be at least {min_length} characters long")
    
    return str_value


def validate_file_path(file_path: Union[str, Path], must_exist: bool = True) -> Path:
    """
    Validate file path.
    
    Args:
        file_path: Path to validate
        must_exist: Whether the file must exist
        
    Returns:
        Path: Validated Path object
        
    Raises:
        ValidationError: If validation fails
    """
    try:
        path = Path(file_path)
    except Exception as e:
        raise ValidationError(f"Invalid file path: {e}")
    
    if must_exist and not path.exists():
        raise ValidationError(f"File does not exist: {path}")
    
    return path


def validate_choice(value: str, choices: List[str], case_sensitive: bool = True) -> str:
    """
    Validate that value is one of the allowed choices.
    
    Args:
        value: Value to validate
        choices: List of allowed choices
        case_sensitive: Whether comparison should be case sensitive
        
    Returns:
        str: Validated value
        
    Raises:
        ValidationError: If validation fails
    """
    if not value:
        raise ValidationError("Value is required")
    
    if not case_sensitive:
        value = value.lower()
        choices = [choice.lower() for choice in choices]
    
    if value not in choices:
        raise ValidationError(f"Value must be one of: {', '.join(choices)}")
    
    return value


def validate_integer(value: str, min_value: int = None, max_value: int = None) -> int:
    """
    Validate integer value.
    
    Args:
        value: String value to convert and validate
        min_value: Minimum allowed value
        max_value: Maximum allowed value
        
    Returns:
        int: Validated integer
        
    Raises:
        ValidationError: If validation fails
    """
    try:
        int_value = int(value)
    except ValueError:
        raise ValidationError(f"Invalid integer: {value}")
    
    if min_value is not None and int_value < min_value:
        raise ValidationError(f"Value must be at least {min_value}")
    
    if max_value is not None and int_value > max_value:
        raise ValidationError(f"Value must be at most {max_value}")
    
    return int_value


def validate_float(value: str, min_value: float = None, max_value: float = None) -> float:
    """
    Validate float value.
    
    Args:
        value: String value to convert and validate
        min_value: Minimum allowed value
        max_value: Maximum allowed value
        
    Returns:
        float: Validated float
        
    Raises:
        ValidationError: If validation fails
    """
    try:
        float_value = float(value)
    except ValueError:
        raise ValidationError(f"Invalid float: {value}")
    
    if min_value is not None and float_value < min_value:
        raise ValidationError(f"Value must be at least {min_value}")
    
    if max_value is not None and float_value > max_value:
        raise ValidationError(f"Value must be at most {max_value}")
    
    return float_value
