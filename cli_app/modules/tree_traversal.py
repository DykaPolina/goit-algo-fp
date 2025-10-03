"""
Tree Traversal Module - Binary Tree Traversal Visualization
Implements DFS and BFS tree traversal visualization with color progression.
"""

import argparse
import uuid
import colorsys
from typing import List, Optional, Dict, Any
from collections import deque
from pathlib import Path

import networkx as nx
import matplotlib.pyplot as plt

from ..core.base_module import BaseModule
from ..core.exceptions import ModuleError


class TreeNode:
    """Node class for binary tree with traversal visualization."""
    
    def __init__(self, key, color="#808080"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color  # Node color for visualization
        self.id = str(uuid.uuid4())  # Unique identifier for each node
        self.visited = False  # Track if node has been visited
        self.visit_order = -1  # Order in which node was visited


class TreeTraversalVisualizer:
    """
    Binary tree traversal visualizer that implements DFS and BFS
    using stack and queue (not recursion) with color progression.
    """
    
    def __init__(self):
        """Initialize the tree traversal visualizer."""
        self.root: Optional[TreeNode] = None
        self.visit_count = 0
        self.traversal_steps: List[Dict[str, Any]] = []
    
    def array_to_tree(self, tree_array: List[int]) -> TreeNode:
        """
        Convert an array to a binary tree structure.
        
        Args:
            tree_array: Array representation of the tree
            
        Returns:
            Root node of the binary tree
        """
        if not tree_array:
            return None
        
        # Create nodes for all elements
        nodes = [TreeNode(val) for val in tree_array]
        
        # Build parent-child relationships
        for i in range(len(tree_array)):
            left_child_idx = 2 * i + 1
            right_child_idx = 2 * i + 2
            
            if left_child_idx < len(tree_array):
                nodes[i].left = nodes[left_child_idx]
            
            if right_child_idx < len(tree_array):
                nodes[i].right = nodes[right_child_idx]
        
        return nodes[0] if nodes else None
    
    def generate_color_progression(self, num_colors: int) -> List[str]:
        """
        Generate a progression of colors from dark to light using 8-bit RGB.
        
        Args:
            num_colors: Number of colors to generate
            
        Returns:
            List of hex color codes
        """
        colors = []
        
        for i in range(num_colors):
            # Use HSV color space for better color progression
            # Start with blue hue and vary saturation and value
            hue = 0.6  # Blue hue
            saturation = 0.8 - (i * 0.6 / max(1, num_colors - 1))  # Decrease saturation
            value = 0.3 + (i * 0.7 / max(1, num_colors - 1))  # Increase brightness
            
            # Convert HSV to RGB
            r, g, b = colorsys.hsv_to_rgb(hue, saturation, value)
            
            # Convert to 8-bit RGB (0-255 range) and then to hex
            r_8bit = int(r * 255)
            g_8bit = int(g * 255)
            b_8bit = int(b * 255)
            
            # Convert to hex format (standard 6-character format)
            hex_color = f"#{r_8bit:02X}{g_8bit:02X}{b_8bit:02X}"
            colors.append(hex_color)
        
        return colors
    
    def reset_tree(self):
        """Reset all nodes to unvisited state."""
        def reset_node(node):
            if node:
                node.visited = False
                node.visit_order = -1
                node.color = "#808080"  # Default gray color
                reset_node(node.left)
                reset_node(node.right)
        
        reset_node(self.root)
        self.visit_count = 0
        self.traversal_steps = []
    
    def dfs_traversal(self, root: TreeNode) -> List[Dict[str, Any]]:
        """
        Perform depth-first traversal using a stack (not recursion).
        
        Args:
            root: Root node of the tree
            
        Returns:
            List of traversal steps with node information
        """
        if not root:
            return []
        
        self.reset_tree()
        stack = [root]
        steps = []
        
        while stack:
            current = stack.pop()
            
            if not current.visited:
                # Mark as visited
                current.visited = True
                current.visit_order = self.visit_count
                self.visit_count += 1
                
                # Add step information
                step = {
                    'node': current.val,
                    'visit_order': current.visit_order,
                    'stack_size': len(stack),
                    'visited_nodes': self._get_visited_nodes()
                }
                steps.append(step)
                
                # Add children to stack (right first, then left for pre-order)
                if current.right:
                    stack.append(current.right)
                if current.left:
                    stack.append(current.left)
        
        return steps
    
    def bfs_traversal(self, root: TreeNode) -> List[Dict[str, Any]]:
        """
        Perform breadth-first traversal using a queue (not recursion).
        
        Args:
            root: Root node of the tree
            
        Returns:
            List of traversal steps with node information
        """
        if not root:
            return []
        
        self.reset_tree()
        queue = deque([root])
        steps = []
        
        while queue:
            current = queue.popleft()
            
            if not current.visited:
                # Mark as visited
                current.visited = True
                current.visit_order = self.visit_count
                self.visit_count += 1
                
                # Add step information
                step = {
                    'node': current.val,
                    'visit_order': current.visit_order,
                    'queue_size': len(queue),
                    'visited_nodes': self._get_visited_nodes()
                }
                steps.append(step)
                
                # Add children to queue
                if current.left:
                    queue.append(current.left)
                if current.right:
                    queue.append(current.right)
        
        return steps
    
    def _get_visited_nodes(self) -> List[int]:
        """Get list of visited node values."""
        visited = []
        
        def collect_visited(node):
            if node and node.visited:
                visited.append(node.val)
                collect_visited(node.left)
                collect_visited(node.right)
        
        collect_visited(self.root)
        return visited
    
    def apply_colors_to_tree(self, color_progression: List[str]):
        """
        Apply colors to tree nodes based on visit order.
        
        Args:
            color_progression: List of colors from dark to light
        """
        def apply_colors(node):
            if node and node.visited:
                if node.visit_order < len(color_progression):
                    node.color = color_progression[node.visit_order]
                apply_colors(node.left)
                apply_colors(node.right)
        
        apply_colors(self.root)
    
    def add_edges(self, graph, node, pos, x=0, y=0, layer=1):
        """
        Add edges to the graph recursively.
        Based on the tree visualization code from Task 4.
        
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
    
    def draw_tree(self, tree_root: TreeNode, output_path: Optional[str] = None, 
                  title: str = "Binary Tree Traversal") -> None:
        """
        Draw the binary tree with current node colors.
        
        Args:
            tree_root: Root node of the tree
            output_path: Optional path to save the image
            title: Title for the visualization
        """
        if not tree_root:
            print("Empty tree - nothing to visualize")
            return
        
        # Create graph and positions
        tree = nx.DiGraph()
        pos = {tree_root.id: (0, 0)}
        tree = self.add_edges(tree, tree_root, pos)
        
        # Extract colors and labels
        colors = [node[1]['color'] for node in tree.nodes(data=True)]
        labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}
        
        # Create visualization
        plt.figure(figsize=(14, 10))
        nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=3000, 
                node_color=colors, with_labels=True, font_size=12, font_weight='bold',
                edgecolors='black', linewidths=2)
        
        plt.title(title, fontsize=18, fontweight='bold', pad=20)
        plt.axis('off')
        
        # Save or show
        if output_path:
            plt.savefig(output_path, dpi=300, bbox_inches='tight', 
                       facecolor='white', edgecolor='none')
            print(f"Tree visualization saved to: {output_path}")
        else:
            plt.show()
        
        plt.close()
    
    def visualize_traversal(self, tree_array: List[int], traversal_type: str, 
                           output_path: Optional[str] = None) -> None:
        """
        Visualize tree traversal with color progression.
        
        Args:
            tree_array: Array representation of the tree
            traversal_type: 'dfs' or 'bfs'
            output_path: Optional path to save the image
        """
        # Create tree from array
        self.root = self.array_to_tree(tree_array)
        if not self.root:
            print("Failed to create tree structure")
            return
        
        # Perform traversal
        if traversal_type.lower() == 'dfs':
            steps = self.dfs_traversal(self.root)
            title = "Depth-First Search (DFS) Traversal"
        elif traversal_type.lower() == 'bfs':
            steps = self.bfs_traversal(self.root)
            title = "Breadth-First Search (BFS) Traversal"
        else:
            print(f"Unknown traversal type: {traversal_type}")
            return
        
        # Generate color progression
        num_nodes = len([n for n in self._get_all_nodes() if n])
        color_progression = self.generate_color_progression(num_nodes)
        
        # Apply colors to tree
        self.apply_colors_to_tree(color_progression)
        
        # Draw the tree
        self.draw_tree(self.root, output_path, title)
        
        # Print traversal information
        print(f"\n{title}")
        print("=" * 50)
        print(f"Tree array: {tree_array}")
        print(f"Traversal order: {[step['node'] for step in steps]}")
        print(f"Number of steps: {len(steps)}")
        print("\nStep details:")
        for i, step in enumerate(steps):
            print(f"  Step {i+1}: Visit node {step['node']} (order: {step['visit_order']})")
    
    def _get_all_nodes(self) -> List[TreeNode]:
        """Get all nodes in the tree."""
        nodes = []
        
        def collect_nodes(node):
            if node:
                nodes.append(node)
                collect_nodes(node.left)
                collect_nodes(node.right)
        
        collect_nodes(self.root)
        return nodes
    
    def create_sample_trees(self) -> Dict[str, List[int]]:
        """
        Create sample tree arrays for demonstration.
        
        Returns:
            Dictionary of sample tree names and arrays
        """
        return {
            "complete_tree": [1, 2, 3, 4, 5, 6, 7],
            "balanced_tree": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
            "unbalanced_tree": [1, 2, 3, 4, 5],
            "single_node": [42],
            "two_nodes": [10, 20],
            "three_nodes": [5, 10, 15],
            "custom_tree": [10, 5, 15, 3, 7, 12, 18, 1, 4, 6, 8, 11, 13, 16, 20]
        }


class TreeTraversalModule(BaseModule):
    """Tree Traversal Module implementation."""

    @property
    def name(self) -> str:
        return "tree-traversal"

    @property
    def description(self) -> str:
        return "Binary tree traversal visualization: DFS and BFS with color progression"

    @property
    def version(self) -> str:
        return "1.0.0"

    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        subparsers = parser.add_subparsers(dest="operation", help="Available operations")
        
        # Traversal visualization operation
        traverse_parser = subparsers.add_parser("traverse", help="Visualize tree traversal")
        traverse_parser.add_argument("--tree", type=str, required=False,
                                    help="Tree array as comma-separated integers (e.g., '1,2,3,4,5')")
        traverse_parser.add_argument("--type", type=str, choices=["dfs", "bfs"], required=True,
                                    help="Traversal type: dfs or bfs")
        traverse_parser.add_argument("--output", type=str, required=False,
                                    help="Output file path for the visualization")
        
        # Compare traversals operation
        compare_parser = subparsers.add_parser("compare", help="Compare DFS and BFS traversals")
        compare_parser.add_argument("--tree", type=str, required=False,
                                   help="Tree array as comma-separated integers")
        compare_parser.add_argument("--output-dir", type=str, default="traversal_comparison",
                                   help="Directory to save comparison visualizations")
        
        # Demo operation
        demo_parser = subparsers.add_parser("demo", help="Run demo with example trees")

    def validate_arguments(self, args: argparse.Namespace) -> None:
        if hasattr(args, 'tree') and args.tree:
            try:
                self.validate_tree_array(args.tree)
            except ValueError as e:
                raise ValueError(str(e))

    def validate_tree_array(self, tree_str: str) -> List[int]:
        """
        Validate and parse tree array from string.
        
        Args:
            tree_str: Comma-separated string of integers
            
        Returns:
            List of integers representing the tree
            
        Raises:
            ValueError: If the string format is invalid
        """
        try:
            tree_array = [int(x.strip()) for x in tree_str.split(',')]
            return tree_array
        except ValueError as e:
            raise ValueError(f"Invalid tree format: {e}. Expected comma-separated integers.")

    def execute(self, args: argparse.Namespace) -> int:
        try:
            self.logger.info("Starting Tree Traversal module execution")
            print(f"=== {self.name.upper()} ===")
            print(f"Description: {self.description}")
            print(f"Version: {self.version}\n")
            
            operation = getattr(args, 'operation', None)
            
            if operation == "traverse":
                return self._execute_traverse(args)
            elif operation == "compare":
                return self._execute_compare(args)
            elif operation == "demo":
                return self._execute_demo()
            else:
                print("Please specify an operation: traverse, compare, or demo")
                return 1
                
        except Exception as e:
            self.logger.error(f"Error in Tree Traversal execution: {str(e)}")
            raise ModuleError(self.name, str(e))

    def _execute_traverse(self, args: argparse.Namespace) -> int:
        """Execute tree traversal visualization."""
        visualizer = TreeTraversalVisualizer()
        
        if args.tree:
            # Use custom tree
            try:
                tree_array = self.validate_tree_array(args.tree)
                print(f"Visualizing {args.type.upper()} traversal for tree: {tree_array}")
            except ValueError as e:
                print(f"❌ Error: {e}")
                return 1
        else:
            # Use default sample tree
            tree_array = [1, 2, 3, 4, 5, 6, 7]
            print(f"Using default sample tree: {tree_array}")
        
        # Generate visualization
        try:
            output_path = args.output
            visualizer.visualize_traversal(tree_array, args.type, output_path)
            
            if output_path:
                print(f"✅ Visualization saved to: {output_path}")
            else:
                print("✅ Visualization displayed")
            
            return 0
            
        except Exception as e:
            print(f"❌ Error creating visualization: {str(e)}")
            return 1

    def _execute_compare(self, args: argparse.Namespace) -> int:
        """Execute comparison of DFS and BFS traversals."""
        visualizer = TreeTraversalVisualizer()
        
        if args.tree:
            try:
                tree_array = self.validate_tree_array(args.tree)
                print(f"Comparing traversals for tree: {tree_array}")
            except ValueError as e:
                print(f"❌ Error: {e}")
                return 1
        else:
            tree_array = [1, 2, 3, 4, 5, 6, 7]
            print(f"Using default sample tree: {tree_array}")
        
        # Create output directory
        output_dir = Path(args.output_dir)
        output_dir.mkdir(exist_ok=True)
        
        try:
            # Generate DFS visualization
            dfs_path = output_dir / "dfs_traversal.png"
            visualizer.visualize_traversal(tree_array, "dfs", str(dfs_path))
            
            # Generate BFS visualization
            bfs_path = output_dir / "bfs_traversal.png"
            visualizer.visualize_traversal(tree_array, "bfs", str(bfs_path))
            
            print(f"\n✅ Comparison visualizations saved to: {output_dir}")
            print(f"  - DFS: {dfs_path}")
            print(f"  - BFS: {bfs_path}")
            
            return 0
            
        except Exception as e:
            print(f"❌ Error creating comparison: {str(e)}")
            return 1

    def _execute_demo(self) -> int:
        """Execute demo with example trees."""
        print("=== DEMO: Binary Tree Traversal Visualization ===\n")
        
        visualizer = TreeTraversalVisualizer()
        sample_trees = visualizer.create_sample_trees()
        
        # Demo 1: Complete tree with DFS
        print("1. Complete Tree - DFS Traversal")
        print("-" * 40)
        complete_tree = sample_trees["complete_tree"]
        print(f"Tree array: {complete_tree}")
        visualizer.visualize_traversal(complete_tree, "dfs", "demo_dfs_complete.png")
        print("✅ Saved: demo_dfs_complete.png\n")
        
        # Demo 2: Complete tree with BFS
        print("2. Complete Tree - BFS Traversal")
        print("-" * 40)
        print(f"Tree array: {complete_tree}")
        visualizer.visualize_traversal(complete_tree, "bfs", "demo_bfs_complete.png")
        print("✅ Saved: demo_bfs_complete.png\n")
        
        # Demo 3: Balanced tree comparison
        print("3. Balanced Tree - Both Traversals")
        print("-" * 40)
        balanced_tree = sample_trees["balanced_tree"]
        print(f"Tree array: {balanced_tree}")
        
        # Create comparison directory
        demo_dir = Path("demo_traversal_comparison")
        demo_dir.mkdir(exist_ok=True)
        
        visualizer.visualize_traversal(balanced_tree, "dfs", str(demo_dir / "balanced_dfs.png"))
        visualizer.visualize_traversal(balanced_tree, "bfs", str(demo_dir / "balanced_bfs.png"))
        
        print(f"✅ Saved to: {demo_dir}/")
        print("  - balanced_dfs.png")
        print("  - balanced_bfs.png\n")
        
        # Demo 4: Custom tree
        print("4. Custom Tree - DFS Traversal")
        print("-" * 40)
        custom_tree = sample_trees["custom_tree"]
        print(f"Tree array: {custom_tree}")
        visualizer.visualize_traversal(custom_tree, "dfs", "demo_dfs_custom.png")
        print("✅ Saved: demo_dfs_custom.png\n")
        
        print("All demo visualizations completed successfully!")
        print("Check the generated PNG files to see the traversal visualizations.")
        return 0


def main():
    """Main entry point for Tree Traversal Module."""
    module = TreeTraversalModule()
    return module.run()


if __name__ == "__main__":
    exit(main())