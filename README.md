# CLI Application

A modular command-line interface application with 7 modules, built with Python.

## Features

- **Modular Architecture**: Clean separation of concerns with 7 independent modules
- **Professional Structure**: Well-organized package structure with proper abstractions
- **Extensible Design**: Easy to add new modules and functionality
- **Comprehensive Logging**: Built-in logging with configurable levels
- **Input Validation**: Robust validation utilities for command-line arguments
- **Error Handling**: Custom exception hierarchy for better error management
- **Configuration Management**: Centralized configuration with environment variable support

## Project Structure

```
cli_app/
├── __init__.py              # Package initialization
├── core/                    # Core functionality
│   ├── __init__.py
│   ├── base_module.py       # Base class for all modules
│   ├── config.py           # Configuration management
│   └── exceptions.py       # Custom exceptions
├── modules/                 # Application modules
│   ├── __init__.py
│   ├── module1.py          # Module 1 implementation
│   ├── module2.py          # Module 2 implementation
│   ├── module3.py          # Module 3 implementation
│   ├── module4.py          # Module 4 implementation
│   ├── module5.py          # Module 5 implementation
│   ├── module6.py          # Module 6 implementation
│   └── module7.py          # Module 7 implementation
└── utils/                   # Utility functions
    ├── __init__.py
    ├── logger.py           # Logging utilities
    └── validators.py       # Input validation utilities

tests/                       # Test files
docs/                        # Documentation
main.py                      # Main CLI entry point
requirements.txt             # Python dependencies
setup.py                     # Package setup
pyproject.toml              # Modern Python project configuration
README.md                   # This file
```

## Installation

### Development Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd cli-app
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install the package in development mode:
```bash
pip install -e .
```

## Usage

### Basic Usage

```bash
# Show help
python main.py --help

# List all available modules
python main.py --list-modules

# Show information about a specific module
python main.py --module-info module1

# Run a specific module
python main.py module1 --option1 "value"
python main.py module2 --config config.json --mode prod
python main.py module3 --data input.txt
```

### Module-Specific Usage

Each module can also be run independently:

```bash
# Run module directly
python -m cli_app.modules.module1 --option1 "value"
python -m cli_app.modules.module2 --config config.json
```

### Available Modules

| Module | Description | Key Options |
|--------|-------------|-------------|
| module1 | First module functionality | `--option1`, `--input`, `--output` |
| module2 | Second module functionality | `--option2`, `--config`, `--mode` |
| module3 | Third module functionality | `--option3`, `--data` |
| module4 | Fourth module functionality | `--option4`, `--source` |
| module5 | Fifth module functionality | `--option5`, `--target` |
| module6 | Sixth module functionality | `--option6`, `--format` |
| module7 | Seventh module functionality | `--option7`, `--batch-size` |

## Configuration

The application supports configuration through:

- **Environment Variables**: Set `LOG_LEVEL`, `LOG_FILE` for logging configuration
- **Configuration Class**: Modify `cli_app/core/config.py` for application settings
- **Module Configuration**: Each module can have its own configuration

### Environment Variables

```bash
export LOG_LEVEL=DEBUG
export LOG_FILE=cli_app.log
```

## Development

### Adding a New Module

1. Create a new module file in `cli_app/modules/`:
```python
from ..core.base_module import BaseModule

class NewModule(BaseModule):
    @property
    def name(self) -> str:
        return "newmodule"
    
    @property
    def description(self) -> str:
        return "New module description"
    
    # Implement other required methods...
```

2. Register the module in `main.py`:
```python
from cli_app.modules.newmodule import NewModule

self.modules["newmodule"] = NewModule
```

3. Update the module registry in `cli_app/modules/__init__.py`

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=cli_app

# Run specific test file
pytest tests/test_module1.py
```

### Code Quality

```bash
# Format code
black cli_app/ tests/

# Lint code
flake8 cli_app/ tests/

# Type checking
mypy cli_app/
```

## Architecture

### Base Module Class

All modules inherit from `BaseModule` which provides:
- Standardized argument parsing
- Logging setup
- Error handling
- Validation framework
- Common CLI patterns

### Configuration System

The `Config` class provides:
- Centralized configuration management
- Environment variable support
- Module-specific settings
- Default value management

### Error Handling

Custom exception hierarchy:
- `CLIAppError`: Base application error
- `ModuleError`: Module-specific errors
- `ConfigurationError`: Configuration issues
- `ValidationError`: Input validation failures

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Future Enhancements

- [ ] Add more sophisticated CLI frameworks (Click, Typer)
- [ ] Implement plugin system for dynamic module loading
- [ ] Add configuration file support (YAML, JSON, TOML)
- [ ] Implement command history and autocompletion
- [ ] Add progress bars and rich output formatting
- [ ] Implement module dependency management
- [ ] Add comprehensive test coverage
- [ ] Create Docker containerization
- [ ] Add CI/CD pipeline configuration
