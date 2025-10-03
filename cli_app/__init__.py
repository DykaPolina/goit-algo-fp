"""
CLI Application Package
A modular command-line interface application with 7 modules.
"""

__version__ = "1.0.0"
__author__ = "CLI App Developer"
__description__ = "Modular CLI Application with 7 modules"

from .core.base_module import BaseModule
from .core.config import Config

__all__ = ["BaseModule", "Config"]
