"""
Tests for heap visualization module functionality.
"""

import pytest
import tempfile
import os
from unittest.mock import Mock, patch

from cli_app.modules.heap_visualization import (
    Node, BinaryHeapVisualizer, HeapVisualizationModule
)


class TestNode:
    """Test Node class."""
    
    def test_node_creation(self):
        """Test node creation."""
        node = Node(42, "red")
        assert node.val == 42
        assert node.color == "red"
        assert node.left is None
        assert node.right is None
        assert node.id is not None
    
    def test_node_default_color(self):
        """Test node creation with default color."""
        node = Node(10)
        assert node.val == 10
        assert node.color == "skyblue"
        assert node.id is not None


class TestBinaryHeapVisualizer:
    """Test BinaryHeapVisualizer class."""
    
    def test_visualizer_initialization(self):
        """Test visualizer initialization."""
        visualizer = BinaryHeapVisualizer()
        assert visualizer.heap_array == []
        assert visualizer.root is None
    
    def test_array_to_tree_empty(self):
        """Test converting empty array to tree."""
        visualizer = BinaryHeapVisualizer()
        root = visualizer.array_to_tree([])
        assert root is None
    
    def test_array_to_tree_single_element(self):
        """Test converting single element array to tree."""
        visualizer = BinaryHeapVisualizer()
        root = visualizer.array_to_tree([42])
        assert root is not None
        assert root.val == 42
        assert root.left is None
        assert root.right is None
    
    def test_array_to_tree_multiple_elements(self):
        """Test converting multiple element array to tree."""
        visualizer = BinaryHeapVisualizer()
        heap_array = [1, 2, 3, 4, 5]
        root = visualizer.array_to_tree(heap_array)
        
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
    
    def test_array_to_tree_complete_binary_tree(self):
        """Test converting complete binary tree array."""
        visualizer = BinaryHeapVisualizer()
        heap_array = [1, 2, 3, 4, 5, 6, 7]
        root = visualizer.array_to_tree(heap_array)
        
        assert root.val == 1
        assert root.left.val == 2
        assert root.right.val == 3
        assert root.left.left.val == 4
        assert root.left.right.val == 5
        assert root.right.left.val == 6
        assert root.right.right.val == 7
    
    def test_validate_heap_array_valid(self):
        """Test validating valid heap array strings."""
        visualizer = BinaryHeapVisualizer()
        
        # Test various valid formats
        assert visualizer.validate_heap_array("1,2,3") == [1, 2, 3]
        assert visualizer.validate_heap_array("1, 2, 3") == [1, 2, 3]
        assert visualizer.validate_heap_array("10,20,30,40") == [10, 20, 30, 40]
        assert visualizer.validate_heap_array("5") == [5]
    
    def test_validate_heap_array_invalid(self):
        """Test validating invalid heap array strings."""
        visualizer = BinaryHeapVisualizer()
        
        with pytest.raises(ValueError, match="Invalid heap format"):
            visualizer.validate_heap_array("1,2,abc")
        
        with pytest.raises(ValueError, match="Invalid heap format"):
            visualizer.validate_heap_array("1.5,2,3")
        
        with pytest.raises(ValueError, match="Invalid heap format"):
            visualizer.validate_heap_array("")
    
    def test_create_sample_heaps(self):
        """Test creating sample heap arrays."""
        visualizer = BinaryHeapVisualizer()
        samples = visualizer.create_sample_heaps()
        
        assert isinstance(samples, dict)
        assert len(samples) > 0
        
        # Check that all samples are valid
        for name, heap_array in samples.items():
            assert isinstance(heap_array, list)
            assert all(isinstance(x, int) for x in heap_array)
            assert len(heap_array) > 0
    
    @patch('matplotlib.pyplot.figure')
    @patch('matplotlib.pyplot.title')
    @patch('matplotlib.pyplot.axis')
    @patch('matplotlib.pyplot.savefig')
    @patch('matplotlib.pyplot.close')
    @patch('networkx.draw')
    def test_draw_heap(self, mock_draw, mock_close, mock_savefig, mock_axis, mock_title, mock_figure):
        """Test drawing heap visualization."""
        visualizer = BinaryHeapVisualizer()
        heap_array = [1, 2, 3]
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            visualizer.draw_heap(heap_array, tmp_file.name, "Test Heap")
            
            # Check that matplotlib functions were called
            mock_figure.assert_called_once()
            mock_title.assert_called_once_with("Test Heap", fontsize=16, fontweight='bold')
            mock_axis.assert_called_once_with('off')
            mock_savefig.assert_called_once()
            mock_close.assert_called_once()
            
            # Clean up
            os.unlink(tmp_file.name)
    
    def test_draw_heap_empty(self):
        """Test drawing empty heap."""
        visualizer = BinaryHeapVisualizer()
        
        # Should not raise error, just print message
        visualizer.draw_heap([], None, "Empty Heap")
    
    def test_add_edges(self):
        """Test adding edges to graph."""
        visualizer = BinaryHeapVisualizer()
        
        # Create a simple tree
        root = Node(1)
        root.left = Node(2)
        root.right = Node(3)
        
        # Mock networkx graph
        mock_graph = Mock()
        mock_graph.add_node = Mock()
        mock_graph.add_edge = Mock()
        
        pos = {}
        result_graph = visualizer.add_edges(mock_graph, root, pos)
        
        # Check that nodes and edges were added
        assert mock_graph.add_node.call_count == 3  # Root + 2 children
        assert mock_graph.add_edge.call_count == 2  # 2 edges from root
        assert result_graph == mock_graph


class TestHeapVisualizationModule:
    """Test HeapVisualizationModule class."""
    
    def test_module_initialization(self):
        """Test module initialization."""
        module = HeapVisualizationModule()
        assert module.name == "heap-visualization"
        assert "heap" in module.description.lower()
        assert module.version == "1.0.0"
    
    def test_module_argument_parser(self):
        """Test module argument parser creation."""
        module = HeapVisualizationModule()
        parser = module.get_argument_parser()
        
        # Test that subparsers are created
        assert hasattr(parser, '_subparsers')
    
    def test_validate_arguments_valid(self):
        """Test argument validation with valid input."""
        module = HeapVisualizationModule()
        
        class MockArgs:
            def __init__(self):
                self.heap = "1,2,3,4,5"
        
        args = MockArgs()
        # Should not raise any exception
        module.validate_arguments(args)
    
    def test_validate_arguments_invalid(self):
        """Test argument validation with invalid input."""
        module = HeapVisualizationModule()
        
        class MockArgs:
            def __init__(self):
                self.heap = "1,2,abc"  # Invalid
        
        args = MockArgs()
        with pytest.raises(ValueError, match="Invalid heap format"):
            module.validate_arguments(args)
    
    @patch('cli_app.modules.heap_visualization.BinaryHeapVisualizer')
    def test_execute_visualize_custom_heap(self, mock_visualizer_class):
        """Test visualize operation with custom heap."""
        # Mock the visualizer instance
        mock_visualizer = Mock()
        mock_visualizer.validate_heap_array.return_value = [1, 2, 3]
        mock_visualizer_class.return_value = mock_visualizer
        
        module = HeapVisualizationModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "visualize"
                self.heap = "1,2,3"
                self.output = "test.png"
                self.title = "Test Heap"
        
        args = MockArgs()
        result = module._execute_visualize(args)
        
        assert result == 0
        mock_visualizer.validate_heap_array.assert_called_once_with("1,2,3")
        mock_visualizer.draw_heap.assert_called_once_with([1, 2, 3], "test.png", "Test Heap")
    
    @patch('cli_app.modules.heap_visualization.BinaryHeapVisualizer')
    def test_execute_visualize_default_heap(self, mock_visualizer_class):
        """Test visualize operation with default heap."""
        # Mock the visualizer instance
        mock_visualizer = Mock()
        mock_visualizer_class.return_value = mock_visualizer
        
        module = HeapVisualizationModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "visualize"
                self.heap = None
                self.output = None
                self.title = "Default Heap"
        
        args = MockArgs()
        result = module._execute_visualize(args)
        
        assert result == 0
        mock_visualizer.draw_heap.assert_called_once_with([1, 2, 3, 4, 5, 6, 7], None, "Default Heap")
    
    @patch('cli_app.modules.heap_visualization.BinaryHeapVisualizer')
    def test_execute_samples(self, mock_visualizer_class):
        """Test samples operation."""
        # Mock the visualizer instance
        mock_visualizer = Mock()
        mock_visualizer.create_sample_heaps.return_value = {
            "test_heap": [1, 2, 3]
        }
        mock_visualizer_class.return_value = mock_visualizer
        
        module = HeapVisualizationModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "samples"
                self.output_dir = "test_dir"
                self.show = False
        
        args = MockArgs()
        result = module._execute_samples(args)
        
        assert result == 0
        mock_visualizer.create_sample_heaps.assert_called_once()
        mock_visualizer.draw_heap.assert_called_once()
    
    def test_execute_invalid_operation(self):
        """Test execution with invalid operation."""
        module = HeapVisualizationModule()
        
        class MockArgs:
            def __init__(self):
                self.operation = "invalid"
        
        args = MockArgs()
        result = module.execute(args)
        
        assert result == 1  # Should return error code
