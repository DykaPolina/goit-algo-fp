"""
Base module class for CLI application modules.
Provides common functionality and interface for all modules.
"""

import argparse
import logging
from abc import ABC, abstractmethod
from typing import List, Optional

from .config import Config
from .exceptions import ModuleError


class BaseModule(ABC):
    """Base class for all CLI application modules."""
    
    def __init__(self, config: Optional[Config] = None):
        """
        Initialize the base module.
        
        Args:
            config: Configuration instance
        """
        self.config = config or Config()
        self.logger = logging.getLogger(self.__class__.__name__)
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup logging for the module."""
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(self.config.LOG_FORMAT)
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.setLevel(getattr(logging, self.config.LOG_LEVEL))
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Module name."""
    
    @property
    @abstractmethod
    def description(self) -> str:
        """Module description."""
    
    @property
    @abstractmethod
    def version(self) -> str:
        """Module version."""
    
    def get_argument_parser(self) -> argparse.ArgumentParser:
        """
        Get argument parser for this module.
        
        Returns:
            argparse.ArgumentParser: Configured argument parser
        """
        parser = argparse.ArgumentParser(
            prog=f"cli_app {self.name}",
            description=self.description,
            formatter_class=argparse.RawDescriptionHelpFormatter
        )
        
        # Add common arguments
        parser.add_argument(
            "--verbose", "-v",
            action="store_true",
            help="Enable verbose output"
        )
        
        parser.add_argument(
            "--version",
            action="version",
            version=f"{self.name} {self.version}"
        )
        
        # Add module-specific arguments
        self.add_arguments(parser)
        
        return parser
    
    @abstractmethod
    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        """
        Add module-specific arguments to the parser.
        
        Args:
            parser: Argument parser to add arguments to
        """
    
    def validate_arguments(self, args: argparse.Namespace) -> None:
        """
        Validate parsed arguments.
        
        Args:
            args: Parsed arguments
            
        Raises:
            ModuleError: If validation fails
        """
        # Override in subclasses for specific validation
    
    @abstractmethod
    def execute(self, args: argparse.Namespace) -> int:
        """
        Execute the module with given arguments.
        
        Args:
            args: Parsed arguments
            
        Returns:
            int: Exit code (0 for success, non-zero for error)
        """
    
    def run(self, args: Optional[List[str]] = None) -> int:
        """
        Run the module with command line arguments.
        
        Args:
            args: Command line arguments (defaults to sys.argv)
            
        Returns:
            int: Exit code
        """
        try:
            parser = self.get_argument_parser()
            parsed_args = parser.parse_args(args)
            
            # Setup verbose logging if requested
            if getattr(parsed_args, 'verbose', False):
                self.logger.setLevel(logging.DEBUG)
            
            # Validate arguments
            self.validate_arguments(parsed_args)
            
            # Execute the module
            self.logger.info(f"Starting {self.name}")
            result = self.execute(parsed_args)
            self.logger.info(f"Completed {self.name} with exit code {result}")
            
            return result
            
        except KeyboardInterrupt:
            self.logger.info("Operation cancelled by user")
            return 130
        except Exception as e:
            self.logger.error(f"Error in {self.name}: {str(e)}")
            raise ModuleError(self.name, str(e))
    
    def print_info(self):
        """Print module information."""
        print(f"Module: {self.name}")
        print(f"Description: {self.description}")
        print(f"Version: {self.version}")
    
    def get_help(self) -> str:
        """Get help text for the module."""
        parser = self.get_argument_parser()
        return parser.format_help()
