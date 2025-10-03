"""
Tests for base module functionality.
"""

import argparse
from unittest.mock import patch

from cli_app.core.base_module import BaseModule
from cli_app.core.config import Config


class TestModule(BaseModule):
    """Test module for testing base functionality."""
    
    def __init__(self, config: Config = None):
        super().__init__(config or Config())
    
    @property
    def name(self) -> str:
        return "test"
    
    @property
    def description(self) -> str:
        return "Test module"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        parser.add_argument("--test-arg", type=str, help="Test argument")
    
    def execute(self, args: argparse.Namespace) -> int:
        return 0


def test_base_module_initialization():
    """Test base module initialization."""
    config = Config()
    module = TestModule(config)
    
    assert module.config == config
    assert module.name == "test"
    assert module.description == "Test module"
    assert module.version == "1.0.0"


def test_base_module_argument_parser():
    """Test argument parser creation."""
    module = TestModule()
    parser = module.get_argument_parser()
    
    assert isinstance(parser, argparse.ArgumentParser)
    assert parser.prog == "cli_app test"


def test_base_module_run():
    """Test module execution."""
    module = TestModule()
    
    with patch('sys.argv', ['test', '--test-arg', 'value']):
        result = module.run(['--test-arg', 'value'])
        assert result == 0


def test_base_module_validation():
    """Test argument validation."""
    module = TestModule()
    args = argparse.Namespace(test_arg="value")
    
    # Should not raise any exception
    module.validate_arguments(args)


def test_base_module_info():
    """Test module information display."""
    module = TestModule()
    
    # Test print_info doesn't crash
    module.print_info()
    
    # Test get_help returns string
    help_text = module.get_help()
    assert isinstance(help_text, str)
    assert "Test module" in help_text
