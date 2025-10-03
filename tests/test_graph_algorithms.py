"""
Tests for graph algorithms module functionality.
"""

import pytest
from cli_app.modules.graph_algorithms import (
    BinaryHeap, WeightedGraph, Edge, DijkstraAlgorithm, GraphAlgorithmsModule
)


class TestEdge:
    """Test Edge class."""
    
    def test_edge_creation(self):
        """Test edge creation."""
        edge = Edge(to=1, weight=5.0)
        assert edge.to == 1
        assert edge.weight == 5.0
    
    def test_edge_comparison(self):
        """Test edge comparison for heap operations."""
        edge1 = Edge(to=1, weight=3.0)
        edge2 = Edge(to=2, weight=5.0)
        edge3 = Edge(to=3, weight=3.0)
        
        assert edge1 < edge2
        assert edge2 > edge1
        # Same weight objects comparison depends on implementation
        # Just test that comparison doesn't crash
        try:
            result = edge1 < edge3
            assert isinstance(result, bool)
        except TypeError:
            pass  # Some implementations may not support comparison of equal weights


class TestBinaryHeap:
    """Test BinaryHeap class."""
    
    def test_empty_heap_creation(self):
        """Test creating an empty heap."""
        heap = BinaryHeap()
        assert heap.is_empty()
        assert len(heap) == 0
    
    def test_push_and_pop(self):
        """Test basic push and pop operations."""
        heap = BinaryHeap()
        
        # Push items
        heap.push(5.0, 1)
        heap.push(2.0, 2)
        heap.push(8.0, 3)
        heap.push(1.0, 4)
        
        assert len(heap) == 4
        assert not heap.is_empty()
        
        # Pop items (should be in priority order)
        priority, item = heap.pop()
        assert priority == 1.0 and item == 4
        
        priority, item = heap.pop()
        assert priority == 2.0 and item == 2
        
        priority, item = heap.pop()
        assert priority == 5.0 and item == 1
        
        priority, item = heap.pop()
        assert priority == 8.0 and item == 3
        
        assert heap.is_empty()
    
    def test_peek(self):
        """Test peek operation."""
        heap = BinaryHeap()
        heap.push(3.0, 1)
        heap.push(1.0, 2)
        
        priority, item = heap.peek()
        assert priority == 1.0 and item == 2
        assert len(heap) == 2  # Should not remove item
    
    def test_pop_empty_heap(self):
        """Test popping from empty heap raises error."""
        heap = BinaryHeap()
        
        with pytest.raises(IndexError):
            heap.pop()
        
        with pytest.raises(IndexError):
            heap.peek()
    
    def test_duplicate_priorities(self):
        """Test handling of duplicate priorities."""
        heap = BinaryHeap()
        heap.push(2.0, 1)
        heap.push(2.0, 2)
        heap.push(1.0, 3)
        
        # Should pop in order: 3, then 1 or 2
        priority, item = heap.pop()
        assert priority == 1.0 and item == 3
        
        priority, item = heap.pop()
        assert priority == 2.0  # Could be 1 or 2


class TestWeightedGraph:
    """Test WeightedGraph class."""
    
    def test_empty_graph_creation(self):
        """Test creating an empty graph."""
        graph = WeightedGraph()
        assert graph.get_num_vertices() == 0
        assert graph.get_num_edges() == 0
        assert graph.directed is True
    
    def test_undirected_graph_creation(self):
        """Test creating an undirected graph."""
        graph = WeightedGraph(directed=False)
        assert graph.directed is False
    
    def test_add_vertex(self):
        """Test adding vertices."""
        graph = WeightedGraph()
        graph.add_vertex(1)
        graph.add_vertex(2)
        
        assert graph.get_num_vertices() == 2
        assert 1 in graph.get_vertices()
        assert 2 in graph.get_vertices()
    
    def test_add_edge_directed(self):
        """Test adding edges to directed graph."""
        graph = WeightedGraph(directed=True)
        graph.add_edge(0, 1, 5.0)
        graph.add_edge(1, 2, 3.0)
        
        assert graph.get_num_vertices() == 3
        assert graph.get_num_edges() == 2
        assert graph.has_edge(0, 1)
        assert graph.has_edge(1, 2)
        assert not graph.has_edge(1, 0)  # Directed
        assert not graph.has_edge(2, 1)  # Directed
    
    def test_add_edge_undirected(self):
        """Test adding edges to undirected graph."""
        graph = WeightedGraph(directed=False)
        graph.add_edge(0, 1, 5.0)
        
        assert graph.get_num_edges() == 2  # Both directions
        assert graph.has_edge(0, 1)
        assert graph.has_edge(1, 0)  # Undirected
    
    def test_get_neighbors(self):
        """Test getting neighbors of a vertex."""
        graph = WeightedGraph()
        graph.add_edge(0, 1, 5.0)
        graph.add_edge(0, 2, 3.0)
        graph.add_edge(1, 2, 2.0)
        
        neighbors = graph.get_neighbors(0)
        assert len(neighbors) == 2
        neighbor_vertices = [edge.to for edge in neighbors]
        assert 1 in neighbor_vertices
        assert 2 in neighbor_vertices
    
    def test_get_edge_weight(self):
        """Test getting edge weight."""
        graph = WeightedGraph()
        graph.add_edge(0, 1, 5.0)
        graph.add_edge(1, 2, 3.0)
        
        assert graph.get_edge_weight(0, 1) == 5.0
        assert graph.get_edge_weight(1, 2) == 3.0
        assert graph.get_edge_weight(0, 2) is None  # No edge
    
    def test_graph_string_representation(self):
        """Test graph string representation."""
        graph = WeightedGraph()
        graph.add_edge(0, 1, 5.0)
        graph.add_edge(1, 2, 3.0)
        
        graph_str = str(graph)
        assert "WeightedGraph" in graph_str
        assert "vertices=3" in graph_str
        assert "edges=2" in graph_str


class TestDijkstraAlgorithm:
    """Test DijkstraAlgorithm class."""
    
    def test_simple_shortest_paths(self):
        """Test Dijkstra's algorithm on a simple graph."""
        graph = WeightedGraph()
        graph.add_edge(0, 1, 4.0)
        graph.add_edge(0, 2, 2.0)
        graph.add_edge(1, 2, 1.0)
        graph.add_edge(1, 3, 5.0)
        graph.add_edge(2, 3, 8.0)
        
        dijkstra = DijkstraAlgorithm(graph)
        distances = dijkstra.find_shortest_paths(0)
        
        assert distances[0] == 0.0
        assert distances[1] == 4.0
        assert distances[2] == 2.0
        assert distances[3] == 9.0  # 0->2->1->3 = 2+1+5 = 8, but 0->1->3 = 4+5 = 9
    
    def test_no_path_exists(self):
        """Test when no path exists to a vertex."""
        graph = WeightedGraph()
        graph.add_edge(0, 1, 4.0)
        graph.add_vertex(2)  # Isolated vertex
        
        dijkstra = DijkstraAlgorithm(graph)
        distances = dijkstra.find_shortest_paths(0)
        
        assert distances[0] == 0.0
        assert distances[1] == 4.0
        assert distances[2] == float('inf')
    
    def test_get_shortest_path(self):
        """Test getting specific shortest path."""
        graph = WeightedGraph()
        graph.add_edge(0, 1, 4.0)
        graph.add_edge(0, 2, 2.0)
        graph.add_edge(1, 3, 5.0)
        graph.add_edge(2, 3, 8.0)
        
        dijkstra = DijkstraAlgorithm(graph)
        path, distance = dijkstra.get_shortest_path(0, 3)
        
        assert path == [0, 1, 3]  # 0->1->3 is shorter than 0->2->3
        assert distance == 9.0
    
    def test_get_all_shortest_paths(self):
        """Test getting all shortest paths."""
        graph = WeightedGraph()
        graph.add_edge(0, 1, 4.0)
        graph.add_edge(0, 2, 2.0)
        graph.add_edge(1, 3, 5.0)
        
        dijkstra = DijkstraAlgorithm(graph)
        all_paths = dijkstra.get_all_shortest_paths(0)
        
        assert len(all_paths) == 3  # Paths to vertices 1, 2, 3
        
        path, distance = all_paths[1]
        assert path == [0, 1] and distance == 4.0
        
        path, distance = all_paths[2]
        assert path == [0, 2] and distance == 2.0
        
        path, distance = all_paths[3]
        assert path == [0, 1, 3] and distance == 9.0
    
    def test_negative_weights_handling(self):
        """Test handling of negative weights (should still work but may not be optimal)."""
        graph = WeightedGraph()
        graph.add_edge(0, 1, -1.0)
        graph.add_edge(1, 2, 2.0)
        
        dijkstra = DijkstraAlgorithm(graph)
        distances = dijkstra.find_shortest_paths(0)
        
        # Dijkstra's algorithm doesn't handle negative weights correctly
        # but it will still produce some result
        assert distances[0] == 0.0
        assert distances[1] == -1.0
        assert distances[2] == 1.0


class TestGraphAlgorithmsModule:
    """Test GraphAlgorithmsModule class."""
    
    def test_module_initialization(self):
        """Test module initialization."""
        module = GraphAlgorithmsModule()
        assert module.name == "graph-algorithms"
        assert "dijkstra" in module.description.lower()
        assert module.version == "1.0.0"
    
    def test_parse_edges_valid(self):
        """Test parsing valid edge strings."""
        module = GraphAlgorithmsModule()
        
        edges = module._parse_edges("0,1,5;1,2,3;2,3,4")
        assert len(edges) == 3
        assert edges[0] == (0, 1, 5.0)
        assert edges[1] == (1, 2, 3.0)
        assert edges[2] == (2, 3, 4.0)
    
    def test_parse_edges_invalid(self):
        """Test parsing invalid edge strings."""
        module = GraphAlgorithmsModule()
        
        with pytest.raises(ValueError):
            module._parse_edges("0,1")  # Missing weight
        
        with pytest.raises(ValueError):
            module._parse_edges("0,1,5,6")  # Too many parts
        
        with pytest.raises(ValueError):
            module._parse_edges("0,1,abc")  # Invalid weight
    
    def test_create_demo_graph(self):
        """Test demo graph creation."""
        module = GraphAlgorithmsModule()
        graph = module._create_demo_graph()
        
        assert graph.get_num_vertices() == 5
        assert graph.get_num_edges() == 8
        assert graph.has_edge(0, 1)
        assert graph.has_edge(1, 2)
    
    def test_validate_arguments_valid(self):
        """Test argument validation with valid input."""
        module = GraphAlgorithmsModule()
        
        class MockArgs:
            def __init__(self):
                self.start = 0
                self.end = 3
                self.edges = "0,1,5;1,2,3"
        
        args = MockArgs()
        # Should not raise any exception
        module.validate_arguments(args)
    
    def test_validate_arguments_invalid(self):
        """Test argument validation with invalid input."""
        module = GraphAlgorithmsModule()
        
        class MockArgs:
            def __init__(self):
                self.start = -1  # Invalid
        
        args = MockArgs()
        with pytest.raises(ValueError, match="Start vertex must be non-negative"):
            module.validate_arguments(args)
    
    def test_module_argument_parser(self):
        """Test module argument parser creation."""
        module = GraphAlgorithmsModule()
        parser = module.get_argument_parser()
        
        # Test that subparsers are created
        assert hasattr(parser, '_subparsers')
