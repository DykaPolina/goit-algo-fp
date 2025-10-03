"""
Modules package for CLI application.
Contains all 7 modules of the application.
"""

from .data_structures import DataStructuresModule
from .fractals import FractalsModule
from .graph_algorithms import GraphAlgorithmsModule
from .heap_visualization import HeapVisualizationModule
from .tree_traversal import TreeTraversalModule
from .algorithms import AlgorithmsModule
from .monte_carlo import MonteCarloModule

__all__ = [
    "DataStructuresModule", "FractalsModule", "GraphAlgorithmsModule", "HeapVisualizationModule", 
    "TreeTraversalModule", "AlgorithmsModule", "MonteCarloModule"
]
