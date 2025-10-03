"""
Custom exceptions for CLI application.
"""


class CLIAppError(Exception):
    """Base exception for CLI application errors."""
    
    def __init__(self, message: str, error_code: int = 1):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class ModuleError(CLIAppError):
    """Exception raised when module execution fails."""
    
    def __init__(self, module_name: str, message: str, error_code: int = 2):
        self.module_name = module_name
        full_message = f"Module '{module_name}': {message}"
        super().__init__(full_message, error_code)


class ConfigurationError(CLIAppError):
    """Exception raised when configuration is invalid."""
    
    def __init__(self, message: str, error_code: int = 3):
        super().__init__(f"Configuration error: {message}", error_code)


class ValidationError(CLIAppError):
    """Exception raised when input validation fails."""
    
    def __init__(self, message: str, error_code: int = 4):
        super().__init__(f"Validation error: {message}", error_code)
