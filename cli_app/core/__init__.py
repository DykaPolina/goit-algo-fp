"""
Core package for CLI application.
Contains base classes, configuration, and utilities.
"""

from .base_module import BaseModule
from .config import Config
from .exceptions import CLIAppError, ModuleError

__all__ = ["BaseModule", "Config", "CLIAppError", "ModuleError"]
