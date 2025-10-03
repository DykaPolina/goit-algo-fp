"""
Heap Visualization Module - Binary Heap Visualization
Implements binary heap visualization using networkx and matplotlib.
"""

import argparse
import uuid
from typing import List, Optional, Dict
from pathlib import Path

import networkx as nx
import matplotlib.pyplot as plt

from ..core.base_module import BaseModule
from ..core.exceptions import ModuleError


class Node:
    """Node class for binary tree/heap visualization."""
    
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color  # Additional argument for storing node color
        self.id = str(uuid.uuid4())  # Unique identifier for each node


class BinaryHeapVisualizer:
    """
    Binary heap visualizer that creates a tree structure from heap array
    and visualizes it using networkx and matplotlib.
    """
    
    def __init__(self):
        """Initialize the heap visualizer."""
        self.heap_array: List[int] = []
        self.root: Optional[Node] = None
    
    def array_to_tree(self, heap_array: List[int]) -> Node:
        """
        Convert a heap array to a binary tree structure.
        
        Args:
            heap_array: Array representation of the heap
            
        Returns:
            Root node of the binary tree
        """
        if not heap_array:
            return None
        
        # Create nodes for all elements
        nodes = [Node(val) for val in heap_array]
        
        # Build parent-child relationships
        for i in range(len(heap_array)):
            left_child_idx = 2 * i + 1
            right_child_idx = 2 * i + 2
            
            if left_child_idx < len(heap_array):
                nodes[i].left = nodes[left_child_idx]
            
            if right_child_idx < len(heap_array):
                nodes[i].right = nodes[right_child_idx]
        
        return nodes[0] if nodes else None
    
    def add_edges(self, graph, node, pos, x=0, y=0, layer=1):
        """
        Add edges to the graph recursively.
        Based on the provided tree visualization code.
        
        Args:
            graph: NetworkX graph
            node: Current node
            pos: Position dictionary
            x, y: Current position coordinates
            layer: Current layer depth
            
        Returns:
            Updated graph
        """
        if node is not None:
            graph.add_node(node.id, color=node.color, label=node.val)
            
            if node.left:
                graph.add_edge(node.id, node.left.id)
                l = x - 1 / 2 ** layer
                pos[node.left.id] = (l, y - 1)
                self.add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
            
            if node.right:
                graph.add_edge(node.id, node.right.id)
                r = x + 1 / 2 ** layer
                pos[node.right.id] = (r, y - 1)
                self.add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
        
        return graph
    
    def draw_heap(self, heap_array: List[int], output_path: Optional[str] = None, 
                  title: str = "Binary Heap Visualization") -> None:
        """
        Draw a binary heap visualization.
        
        Args:
            heap_array: Array representation of the heap
            output_path: Optional path to save the image
            title: Title for the visualization
        """
        if not heap_array:
            print("Empty heap - nothing to visualize")
            return
        
        # Convert array to tree structure
        root = self.array_to_tree(heap_array)
        if root is None:
            print("Failed to create tree structure")
            return
        
        # Create graph and positions
        tree = nx.DiGraph()
        pos = {root.id: (0, 0)}
        tree = self.add_edges(tree, root, pos)
        
        # Extract colors and labels
        colors = [node[1]['color'] for node in tree.nodes(data=True)]
        labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}
        
        # Create visualization
        plt.figure(figsize=(12, 8))
        nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, 
                node_color=colors, with_labels=True, font_size=10, font_weight='bold')
        
        plt.title(title, fontsize=16, fontweight='bold')
        plt.axis('off')
        
        # Save or show
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight', 
                       facecolor='white', edgecolor='none')
            print(f"Heap visualization saved to: {output_path}")
        else:
            plt.show()
        
        plt.close()
    
    def create_sample_heaps(self) -> Dict[str, List[int]]:
        """
        Create sample heap arrays for demonstration.
        
        Returns:
            Dictionary of sample heap names and arrays
        """
        return {
            "min_heap_1": [1, 2, 3, 4, 5, 6, 7],
            "min_heap_2": [1, 3, 2, 6, 4, 5, 7, 8, 9],
            "max_heap_1": [9, 8, 7, 6, 5, 4, 3],
            "max_heap_2": [15, 10, 12, 8, 9, 11, 7, 5, 6, 4],
            "random_heap": [5, 3, 8, 1, 9, 6, 2, 7, 4],
            "single_node": [42],
            "two_nodes": [10, 20],
            "three_nodes": [5, 10, 15]
        }
    
    def validate_heap_array(self, heap_str: str) -> List[int]:
        """
        Validate and parse heap array from string.
        
        Args:
            heap_str: Comma-separated string of integers
            
        Returns:
            List of integers representing the heap
            
        Raises:
            ValueError: If the string format is invalid
        """
        try:
            heap_array = [int(x.strip()) for x in heap_str.split(',')]
            return heap_array
        except ValueError as e:
            raise ValueError(f"Invalid heap format: {e}. Expected comma-separated integers.")


class HeapVisualizationModule(BaseModule):
    """Heap Visualization Module implementation."""

    @property
    def name(self) -> str:
        return "heap-visualization"

    @property
    def description(self) -> str:
        return "Binary heap visualization using networkx and matplotlib"

    @property
    def version(self) -> str:
        return "1.0.0"

    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        subparsers = parser.add_subparsers(dest="operation", help="Available operations")
        
        # Visualize heap operation
        visualize_parser = subparsers.add_parser("visualize", help="Visualize a binary heap")
        visualize_parser.add_argument("--heap", type=str, required=False,
                                     help="Heap array as comma-separated integers (e.g., '1,2,3,4,5')")
        visualize_parser.add_argument("--output", type=str, required=False,
                                     help="Output file path for the visualization")
        visualize_parser.add_argument("--title", type=str, default="Binary Heap Visualization",
                                     help="Title for the visualization")
        
        # Sample heaps operation
        samples_parser = subparsers.add_parser("samples", help="Show sample heap visualizations")
        samples_parser.add_argument("--output-dir", type=str, default="heap_visualizations",
                                   help="Directory to save sample visualizations")
        samples_parser.add_argument("--show", action="store_true",
                                   help="Show visualizations instead of saving")
        
        # Demo operation
        demo_parser = subparsers.add_parser("demo", help="Run demo with example heaps")

    def validate_arguments(self, args: argparse.Namespace) -> None:
        if hasattr(args, 'heap') and args.heap:
            try:
                visualizer = BinaryHeapVisualizer()
                visualizer.validate_heap_array(args.heap)
            except ValueError as e:
                raise ValueError(str(e))

    def execute(self, args: argparse.Namespace) -> int:
        try:
            self.logger.info("Starting Heap Visualization module execution")
            print(f"=== {self.name.upper()} ===")
            print(f"Description: {self.description}")
            print(f"Version: {self.version}\n")
            
            operation = getattr(args, 'operation', None)
            
            if operation == "visualize":
                return self._execute_visualize(args)
            elif operation == "samples":
                return self._execute_samples(args)
            elif operation == "demo":
                return self._execute_demo()
            else:
                print("Please specify an operation: visualize, samples, or demo")
                return 1
                
        except Exception as e:
            self.logger.error(f"Error in Heap Visualization execution: {str(e)}")
            raise ModuleError(self.name, str(e))

    def _execute_visualize(self, args: argparse.Namespace) -> int:
        """Execute heap visualization."""
        visualizer = BinaryHeapVisualizer()
        
        if args.heap:
            # Use custom heap
            try:
                heap_array = visualizer.validate_heap_array(args.heap)
                print(f"Visualizing custom heap: {heap_array}")
            except ValueError as e:
                print(f"❌ Error: {e}")
                return 1
        else:
            # Use default sample heap
            heap_array = [1, 2, 3, 4, 5, 6, 7]
            print(f"Using default sample heap: {heap_array}")
        
        # Generate visualization
        try:
            output_path = args.output
            title = args.title
            
            print(f"Creating visualization: {title}")
            visualizer.draw_heap(heap_array, output_path, title)
            
            if output_path:
                print(f"✅ Visualization saved to: {output_path}")
            else:
                print("✅ Visualization displayed")
            
            return 0
            
        except Exception as e:
            print(f"❌ Error creating visualization: {str(e)}")
            return 1

    def _execute_samples(self, args: argparse.Namespace) -> int:
        """Execute sample heap visualizations."""
        visualizer = BinaryHeapVisualizer()
        sample_heaps = visualizer.create_sample_heaps()
        
        print("Creating sample heap visualizations...")
        print(f"Found {len(sample_heaps)} sample heaps\n")
        
        if args.show:
            # Show visualizations
            for name, heap_array in sample_heaps.items():
                print(f"Showing: {name} - {heap_array}")
                visualizer.draw_heap(heap_array, title=f"Sample: {name}")
        else:
            # Save visualizations
            output_dir = Path(args.output_dir)
            output_dir.mkdir(exist_ok=True)
            
            for name, heap_array in sample_heaps.items():
                output_path = output_dir / f"{name}.png"
                print(f"Creating: {name} - {heap_array}")
                visualizer.draw_heap(heap_array, str(output_path), f"Sample: {name}")
            
            print(f"\n✅ All sample visualizations saved to: {output_dir}")
        
        return 0

    def _execute_demo(self) -> int:
        """Execute demo with example heaps."""
        print("=== DEMO: Binary Heap Visualization ===\n")
        
        visualizer = BinaryHeapVisualizer()
        
        # Demo 1: Basic min heap
        print("1. Basic Min Heap")
        print("-" * 30)
        min_heap = [1, 2, 3, 4, 5, 6, 7]
        print(f"Heap array: {min_heap}")
        print("This represents a complete binary tree where each parent is smaller than its children.")
        visualizer.draw_heap(min_heap, "demo_min_heap.png", "Demo: Min Heap")
        print("✅ Saved: demo_min_heap.png\n")
        
        # Demo 2: Max heap
        print("2. Max Heap")
        print("-" * 30)
        max_heap = [15, 10, 12, 8, 9, 11, 7, 5, 6, 4]
        print(f"Heap array: {max_heap}")
        print("This represents a complete binary tree where each parent is larger than its children.")
        visualizer.draw_heap(max_heap, "demo_max_heap.png", "Demo: Max Heap")
        print("✅ Saved: demo_max_heap.png\n")
        
        # Demo 3: Custom heap
        print("3. Custom Heap")
        print("-" * 30)
        custom_heap = [5, 3, 8, 1, 9, 6, 2, 7, 4]
        print(f"Heap array: {custom_heap}")
        print("This shows how any array can be visualized as a binary tree structure.")
        visualizer.draw_heap(custom_heap, "demo_custom_heap.png", "Demo: Custom Heap")
        print("✅ Saved: demo_custom_heap.png\n")
        
        # Demo 4: Single node
        print("4. Single Node Heap")
        print("-" * 30)
        single_heap = [42]
        print(f"Heap array: {single_heap}")
        print("The simplest case - a heap with just one element.")
        visualizer.draw_heap(single_heap, "demo_single_heap.png", "Demo: Single Node")
        print("✅ Saved: demo_single_heap.png\n")
        
        print("All demo visualizations completed successfully!")
        print("Check the generated PNG files to see the heap structures.")
        return 0


def main():
    """Main entry point for Heap Visualization Module."""
    module = HeapVisualizationModule()
    return module.run()


if __name__ == "__main__":
    exit(main())