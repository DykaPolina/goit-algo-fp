"""
Configuration module for CLI application.
Contains application settings and constants.
"""

import os
from typing import Dict, Any
from dataclasses import dataclass


@dataclass
class Config:
    """Application configuration class."""
    
    # Application settings
    APP_NAME: str = "CLI Application"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "Modular CLI Application with 7 modules"
    
    # Logging settings
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_FILE: str = os.getenv("LOG_FILE", "cli_app.log")
    
    # Module settings
    MODULES: Dict[str, Dict[str, Any]] = None
    
    def __post_init__(self):
        """Initialize default module configurations."""
        if self.MODULES is None:
            self.MODULES = {
                "data-structures": {
                    "name": "Data Structures",
                    "description": "Singly linked list operations: sorting, reversing, and merging",
                    "enabled": True,
                    "options": ["reverse", "sort", "merge", "demo"]
                },
                "fractals": {
                    "name": "Fractals",
                    "description": "Fractal generation: Pythagorean tree fractal using recursion",
                    "enabled": True,
                    "options": ["pythagorean", "demo"]
                },
                "graph-algorithms": {
                    "name": "Graph Algorithms",
                    "description": "Dijkstra's algorithm with binary heap for shortest paths",
                    "enabled": True,
                    "options": ["dijkstra", "create-graph", "demo"]
                },
                "heap-visualization": {
                    "name": "Heap Visualization",
                    "description": "Binary heap visualization using networkx and matplotlib",
                    "enabled": True,
                    "options": ["visualize", "samples", "demo"]
                },
                "tree-traversal": {
                    "name": "Tree Traversal",
                    "description": "Binary tree traversal visualization: DFS and BFS with color progression",
                    "enabled": True,
                    "options": ["traverse", "compare", "demo"]
                },
                "algorithms": {
                    "name": "Algorithms",
                    "description": "Greedy algorithms and dynamic programming for food selection optimization",
                    "enabled": True,
                    "options": ["greedy", "dynamic", "compare", "info", "demo"]
                },
                "monte-carlo": {
                    "name": "Monte Carlo",
                    "description": "Monte Carlo simulation for dice rolling and probability calculation",
                    "enabled": True,
                    "options": ["simulate", "convergence", "theoretical", "demo"]
                }
            }
    
    @classmethod
    def from_env(cls) -> "Config":
        """Create configuration from environment variables."""
        return cls(
            LOG_LEVEL=os.getenv("LOG_LEVEL", "INFO"),
            LOG_FILE=os.getenv("LOG_FILE", "cli_app.log")
        )
    
    def get_module_config(self, module_name: str) -> Dict[str, Any]:
        """Get configuration for a specific module."""
        return self.MODULES.get(module_name, {})
    
    def is_module_enabled(self, module_name: str) -> bool:
        """Check if a module is enabled."""
        config = self.get_module_config(module_name)
        return config.get("enabled", False)


# Global configuration instance
config = Config()
