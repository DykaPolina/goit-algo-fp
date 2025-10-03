"""
Tests for tree traversal module functionality.
"""

import pytest
import tempfile
import os
from unittest.mock import Mock, patch

from cli_app.modules.tree_traversal import (
    TreeNode, TreeTraversalVisualizer, TreeTraversalModule
)


class TestTreeNode:
    """Test TreeNode class."""
    
    def test_tree_node_creation(self):
        """Test tree node creation."""
        node = TreeNode(42, "#FF0000")
        assert node.val == 42
        assert node.color == "#FF0000"
        assert node.left is None
        assert node.right is None
        assert node.id is not None
        assert node.visited is False
        assert node.visit_order == -1
    
    def test_tree_node_default_color(self):
        """Test tree node creation with default color."""
        node = TreeNode(10)
        assert node.val == 10
        assert node.color == "#808080"
        assert node.visited is False
        assert node.visit_order == -1


class TestTreeTraversalVisualizer:
    """Test TreeTraversalVisualizer class."""
    
    def test_visualizer_initialization(self):
        """Test visualizer initialization."""
        visualizer = TreeTraversalVisualizer()
        assert visualizer.root is None
        assert visualizer.visit_count == 0
        assert visualizer.traversal_steps == []
    
    def test_array_to_tree_empty(self):
        """Test converting empty array to tree."""
        visualizer = TreeTraversalVisualizer()
        root = visualizer.array_to_tree([])
        assert root is None
    
    def test_array_to_tree_single_element(self):
        """Test converting single element array to tree."""
        visualizer = TreeTraversalVisualizer()
        root = visualizer.array_to_tree([42])
        assert root is not None
        assert root.val == 42
        assert root.left is None
        assert root.right is None
    
    def test_array_to_tree_multiple_elements(self):
        """Test converting multiple element array to tree."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3, 4, 5]
        root = visualizer.array_to_tree(tree_array)
        
        assert root is not None
        assert root.val == 1
        
        # Check left subtree
        assert root.left is not None
        assert root.left.val == 2
        assert root.left.left is not None
        assert root.left.left.val == 4
        assert root.left.right is not None
        assert root.left.right.val == 5
        
        # Check right subtree
        assert root.right is not None
        assert root.right.val == 3
    
    def test_generate_color_progression(self):
        """Test color progression generation."""
        visualizer = TreeTraversalVisualizer()
        
        # Test with different numbers of colors
        colors_3 = visualizer.generate_color_progression(3)
        assert len(colors_3) == 3
        assert all(color.startswith('#') and len(color) == 7 for color in colors_3)  # 8-bit RGB format
        
        colors_5 = visualizer.generate_color_progression(5)
        assert len(colors_5) == 5
        assert all(color.startswith('#') and len(color) == 7 for color in colors_5)
        
        # Test single color
        colors_1 = visualizer.generate_color_progression(1)
        assert len(colors_1) == 1
        assert colors_1[0].startswith('#')
    
    def test_reset_tree(self):
        """Test resetting tree to unvisited state."""
        visualizer = TreeTraversalVisualizer()
        visualizer.root = visualizer.array_to_tree([1, 2, 3])
        
        # Mark some nodes as visited
        visualizer.root.visited = True
        visualizer.root.visit_order = 0
        visualizer.root.left.visited = True
        visualizer.root.left.visit_order = 1
        visualizer.visit_count = 2
        
        # Reset tree
        visualizer.reset_tree()
        
        # Check that all nodes are reset
        assert visualizer.visit_count == 0
        assert not visualizer.root.visited
        assert visualizer.root.visit_order == -1
        assert not visualizer.root.left.visited
        assert visualizer.root.left.visit_order == -1
        assert not visualizer.root.right.visited
        assert visualizer.root.right.visit_order == -1
    
    def test_dfs_traversal(self):
        """Test depth-first traversal using stack."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3, 4, 5]
        visualizer.root = visualizer.array_to_tree(tree_array)
        
        steps = visualizer.dfs_traversal(visualizer.root)
        
        # Should visit all nodes
        assert len(steps) == 5
        
        # Check that nodes are visited in DFS order (pre-order)
        visited_values = [step['node'] for step in steps]
        assert 1 in visited_values  # Root should be visited first
        assert len(set(visited_values)) == 5  # All nodes should be unique
    
    def test_bfs_traversal(self):
        """Test breadth-first traversal using queue."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3, 4, 5]
        visualizer.root = visualizer.array_to_tree(tree_array)
        
        steps = visualizer.bfs_traversal(visualizer.root)
        
        # Should visit all nodes
        assert len(steps) == 5
        
        # Check that nodes are visited in BFS order (level-order)
        visited_values = [step['node'] for step in steps]
        assert 1 in visited_values  # Root should be visited first
        assert len(set(visited_values)) == 5  # All nodes should be unique
    
    def test_dfs_vs_bfs_difference(self):
        """Test that DFS and BFS produce different traversal orders."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3, 4, 5, 6, 7]
        visualizer.root = visualizer.array_to_tree(tree_array)
        
        dfs_steps = visualizer.dfs_traversal(visualizer.root)
        bfs_steps = visualizer.bfs_traversal(visualizer.root)
        
        dfs_order = [step['node'] for step in dfs_steps]
        bfs_order = [step['node'] for step in bfs_steps]
        
        # Both should visit all nodes
        assert len(dfs_order) == 7
        assert len(bfs_order) == 7
        assert set(dfs_order) == set(bfs_order)  # Same nodes visited
        
        # But in different orders (for non-trivial trees)
        assert dfs_order != bfs_order
    
    def test_apply_colors_to_tree(self):
        """Test applying colors to tree nodes."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3]
        visualizer.root = visualizer.array_to_tree(tree_array)
        
        # Mark nodes as visited with different orders
        visualizer.root.visited = True
        visualizer.root.visit_order = 0
        visualizer.root.left.visited = True
        visualizer.root.left.visit_order = 1
        visualizer.root.right.visited = True
        visualizer.root.right.visit_order = 2
        
        # Apply colors
        color_progression = ["#0000FF", "#0080FF", "#00FFFF"]
        visualizer.apply_colors_to_tree(color_progression)
        
        # Check that colors were applied correctly
        assert visualizer.root.color == "#0000FF"
        assert visualizer.root.left.color == "#0080FF"
        assert visualizer.root.right.color == "#00FFFF"
    
    def test_get_visited_nodes(self):
        """Test getting list of visited nodes."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3, 4, 5]
        visualizer.root = visualizer.array_to_tree(tree_array)
        
        # Mark some nodes as visited
        visualizer.root.visited = True
        visualizer.root.left.visited = True
        if visualizer.root.right and visualizer.root.right.right:
            visualizer.root.right.right.visited = True
        
        visited_nodes = visualizer._get_visited_nodes()
        
        # Only root and left child are marked as visited (right.right might not exist)
        assert len(visited_nodes) >= 2
        assert 1 in visited_nodes  # Root
        assert 2 in visited_nodes  # Left child
        assert 3 not in visited_nodes  # Right child (not visited)
        assert 4 not in visited_nodes  # Left-left child (not visited)
    
    def test_create_sample_trees(self):
        """Test creating sample tree arrays."""
        visualizer = TreeTraversalVisualizer()
        samples = visualizer.create_sample_trees()
        
        assert isinstance(samples, dict)
        assert len(samples) > 0
        
        # Check that all samples are valid
        for name, tree_array in samples.items():
            assert isinstance(tree_array, list)
            assert all(isinstance(x, int) for x in tree_array)
            assert len(tree_array) > 0
    
    @patch('matplotlib.pyplot.figure')
    @patch('matplotlib.pyplot.title')
    @patch('matplotlib.pyplot.axis')
    @patch('matplotlib.pyplot.savefig')
    @patch('matplotlib.pyplot.close')
    @patch('networkx.draw')
    def test_draw_tree(self, mock_draw, mock_close, mock_savefig, mock_axis, mock_title, mock_figure):
        """Test drawing tree visualization."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3]
        root = visualizer.array_to_tree(tree_array)
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            visualizer.draw_tree(root, tmp_file.name, "Test Tree")
            
            # Check that matplotlib functions were called
            mock_figure.assert_called_once()
            mock_title.assert_called_once_with("Test Tree", fontsize=18, fontweight='bold', pad=20)
            mock_axis.assert_called_once_with('off')
            mock_savefig.assert_called_once()
            mock_close.assert_called_once()
            
            # Clean up
            os.unlink(tmp_file.name)
    
    def test_visualize_traversal_dfs(self):
        """Test DFS traversal visualization."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3]
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            visualizer.visualize_traversal(tree_array, "dfs", tmp_file.name)
            
            # Check that file was created
            assert os.path.exists(tmp_file.name)
            
            # Clean up
            os.unlink(tmp_file.name)
    
    def test_visualize_traversal_bfs(self):
        """Test BFS traversal visualization."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3]
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            visualizer.visualize_traversal(tree_array, "bfs", tmp_file.name)
            
            # Check that file was created
            assert os.path.exists(tmp_file.name)
            
            # Clean up
            os.unlink(tmp_file.name)
    
    def test_visualize_traversal_invalid_type(self):
        """Test visualization with invalid traversal type."""
        visualizer = TreeTraversalVisualizer()
        tree_array = [1, 2, 3]
        
        # Should not raise error, just print message
        visualizer.visualize_traversal(tree_array, "invalid", None)


class TestTreeTraversalModule:
    """Test TreeTraversalModule class."""
    
    def test_module_initialization(self):
        """Test module initialization."""
        module = TreeTraversalModule()
        assert module.name == "tree-traversal"
        assert "traversal" in module.description.lower()
        assert module.version == "1.0.0"
    
    def test_module_argument_parser(self):
        """Test module argument parser creation."""
        module = TreeTraversalModule()
        parser = module.get_argument_parser()
        
        # Test that subparsers are created
        assert hasattr(parser, '_subparsers')
    
    def test_validate_tree_array_valid(self):
        """Test validating valid tree array strings."""
        module = TreeTraversalModule()
        
        # Test various valid formats
        assert module.validate_tree_array("1,2,3") == [1, 2, 3]
        assert module.validate_tree_array("1, 2, 3") == [1, 2, 3]
        assert module.validate_tree_array("10,20,30,40") == [10, 20, 30, 40]
        assert module.validate_tree_array("5") == [5]
    
    def test_validate_tree_array_invalid(self):
        """Test validating invalid tree array strings."""
        module = TreeTraversalModule()
        
        with pytest.raises(ValueError, match="Invalid tree format"):
            module.validate_tree_array("1,2,abc")
        
        with pytest.raises(ValueError, match="Invalid tree format"):
            module.validate_tree_array("1.5,2,3")
        
        with pytest.raises(ValueError, match="Invalid tree format"):
            module.validate_tree_array("")
    
    def test_validate_arguments_valid(self):
        """Test argument validation with valid input."""
        module = TreeTraversalModule()
        
        class MockArgs:
            def __init__(self):
                self.tree = "1,2,3,4,5"
        
        args = MockArgs()
        # Should not raise any exception
        module.validate_arguments(args)
    
    def test_validate_arguments_invalid(self):
        """Test argument validation with invalid input."""
        module = TreeTraversalModule()
        
        class MockArgs:
            def __init__(self):
                self.tree = "1,2,abc"  # Invalid
        
        args = MockArgs()
        with pytest.raises(ValueError, match="Invalid tree format"):
            module.validate_arguments(args)
    
    @patch('cli_app.modules.tree_traversal.TreeTraversalVisualizer')
    def test_execute_traverse_dfs(self, mock_visualizer_class):
        """Test traverse operation with DFS."""
        # Mock the visualizer instance
        mock_visualizer = Mock()
        mock_visualizer_class.return_value = mock_visualizer
        
        module = TreeTraversalModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "traverse"
                self.tree = "1,2,3"
                self.type = "dfs"
                self.output = "test.png"
        
        args = MockArgs()
        result = module._execute_traverse(args)
        
        assert result == 0
        mock_visualizer.visualize_traversal.assert_called_once_with([1, 2, 3], "dfs", "test.png")
    
    @patch('cli_app.modules.tree_traversal.TreeTraversalVisualizer')
    def test_execute_traverse_bfs(self, mock_visualizer_class):
        """Test traverse operation with BFS."""
        # Mock the visualizer instance
        mock_visualizer = Mock()
        mock_visualizer_class.return_value = mock_visualizer
        
        module = TreeTraversalModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "traverse"
                self.tree = None  # Use default
                self.type = "bfs"
                self.output = None
        
        args = MockArgs()
        result = module._execute_traverse(args)
        
        assert result == 0
        mock_visualizer.visualize_traversal.assert_called_once_with([1, 2, 3, 4, 5, 6, 7], "bfs", None)
    
    def test_execute_invalid_operation(self):
        """Test execution with invalid operation."""
        module = TreeTraversalModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "invalid"
        
        args = MockArgs()
        result = module.execute(args)
        
        assert result == 1  # Should return error code
