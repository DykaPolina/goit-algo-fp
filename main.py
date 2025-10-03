#!/usr/bin/env python3
"""
Main CLI Application Entry Point
Modular CLI Application with 7 modules.
"""

import argparse
import sys
from typing import Dict, Type

from cli_app.core.config import Config
from cli_app.core.exceptions import CLIAppError, ModuleError
from cli_app.utils.logger import get_logger
from cli_app.modules import (
    DataStructuresModule, FractalsModule, GraphAlgorithmsModule, HeapVisualizationModule, 
    TreeTraversalModule, AlgorithmsModule, MonteCarloModule
)


class CLIApplication:
    """Main CLI application class."""
    
    def __init__(self):
        """Initialize the CLI application."""
        self.config = Config()
        self.logger = get_logger("CLIApp", self.config)
        
        # Module registry
        self.modules: Dict[str, Type] = {
            "data-structures": DataStructuresModule,
            "fractals": FractalsModule,
            "graph-algorithms": GraphAlgorithmsModule,
            "heap-visualization": HeapVisualizationModule,
            "tree-traversal": TreeTraversalModule,
            "algorithms": AlgorithmsModule,
            "monte-carlo": MonteCarloModule,
        }
    
    def get_argument_parser(self) -> argparse.ArgumentParser:
        """Get the main argument parser."""
        parser = argparse.ArgumentParser(
            prog="cli_app",
            description=self.config.APP_DESCRIPTION,
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  cli_app module1 --option1 "value"
  cli_app module2 --config config.json --mode prod
  cli_app module3 --data input.txt
  cli_app --list-modules
  cli_app --version
            """
        )
        
        # Global options
        parser.add_argument(
            "--version",
            action="version",
            version=f"{self.config.APP_NAME} {self.config.APP_VERSION}"
        )
        
        parser.add_argument(
            "--verbose", "-v",
            action="store_true",
            help="Enable verbose output"
        )
        
        parser.add_argument(
            "--list-modules",
            action="store_true",
            help="List all available modules"
        )
        
        parser.add_argument(
            "--module-info",
            type=str,
            help="Show information about a specific module"
        )
        
        # Create subparsers for modules
        subparsers = parser.add_subparsers(
            dest="module",
            help="Available modules",
            metavar="MODULE"
        )
        
        # Add subparsers for each module
        for module_name, module_class in self.modules.items():
            module_instance = module_class(self.config)
            module_parser = subparsers.add_parser(
                module_name,
                help=module_instance.description,
                description=module_instance.description
            )
            
            # Add module-specific arguments
            module_instance.add_arguments(module_parser)
        
        return parser
    
    def list_modules(self):
        """List all available modules."""
        print(f"{self.config.APP_NAME} - Available Modules")
        print("=" * 50)
        
        for module_name, module_class in self.modules.items():
            module_instance = module_class(self.config)
            status = "✓" if self.config.is_module_enabled(module_name) else "✗"
            print(f"{status} {module_name:12} - {module_instance.description}")
        
        print(f"\nTotal modules: {len(self.modules)}")
    
    def show_module_info(self, module_name: str):
        """Show information about a specific module."""
        if module_name not in self.modules:
            print(f"Error: Module '{module_name}' not found.")
            print(f"Available modules: {', '.join(self.modules.keys())}")
            return 1
        
        module_class = self.modules[module_name]
        module_instance = module_class(self.config)
        
        print(f"Module Information: {module_name}")
        print("=" * 40)
        module_instance.print_info()
        print()
        print("Help:")
        print(module_instance.get_help())
        
        return 0
    
    def run_module(self, module_name: str, args: argparse.Namespace) -> int:
        """Run a specific module."""
        if module_name not in self.modules:
            raise CLIAppError(f"Module '{module_name}' not found")
        
        if not self.config.is_module_enabled(module_name):
            raise CLIAppError(f"Module '{module_name}' is disabled")
        
        try:
            module_class = self.modules[module_name]
            module_instance = module_class(self.config)
            
            # Set up verbose logging if requested
            if getattr(args, 'verbose', False):
                module_instance.logger.setLevel(10)  # DEBUG level
            
            # Execute the module
            return module_instance.execute(args)
            
        except ModuleError:
            raise
        except Exception as e:
            raise ModuleError(module_name, f"Unexpected error: {str(e)}")
    
    def run(self, args: list = None) -> int:
        """Run the CLI application."""
        try:
            parser = self.get_argument_parser()
            parsed_args = parser.parse_args(args)
            
            # Set up verbose logging if requested
            if getattr(parsed_args, 'verbose', False):
                self.logger.setLevel(10)  # DEBUG level
            
            self.logger.info(f"Starting {self.config.APP_NAME}")
            
            # Handle special commands
            if getattr(parsed_args, 'list_modules', False):
                self.list_modules()
                return 0
            
            if getattr(parsed_args, 'module_info', None):
                return self.show_module_info(parsed_args.module_info)
            
            # Run module if specified
            if getattr(parsed_args, 'module', None):
                return self.run_module(parsed_args.module, parsed_args)
            
            # No module specified, show help
            parser.print_help()
            return 1
            
        except KeyboardInterrupt:
            self.logger.info("Operation cancelled by user")
            return 130
        except CLIAppError as e:
            self.logger.error(f"Application error: {e.message}")
            return e.error_code
        except Exception as e:
            self.logger.error(f"Unexpected error: {str(e)}")
            return 1
        finally:
            self.logger.info(f"Exiting {self.config.APP_NAME}")


def main():
    """Main entry point."""
    app = CLIApplication()
    return app.run()


if __name__ == "__main__":
    sys.exit(main())