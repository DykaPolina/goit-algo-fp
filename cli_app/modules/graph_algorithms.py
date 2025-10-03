"""
Graph Algorithms Module - Dijkstra's Algorithm with Binary Heap
Implements Dijkstra's algorithm for finding shortest paths in weighted graphs using a binary heap.
"""

import argparse
import heapq
from typing import Dict, List, Tuple, Optional, Set
from dataclasses import dataclass
from collections import defaultdict

from ..core.base_module import BaseModule
from ..core.exceptions import ModuleError


@dataclass
class Edge:
    """Represents an edge in a weighted graph."""
    to: int
    weight: float
    
    def __lt__(self, other):
        """For heap operations - compare by weight."""
        return self.weight < other.weight


class BinaryHeap:
    """
    Binary heap (min-heap) implementation for priority queue operations.
    Used to optimize vertex selection in Dijkstra's algorithm.
    """
    
    def __init__(self):
        """Initialize an empty binary heap."""
        self.heap: List[Tuple[float, int]] = []
        self.size = 0
    
    def push(self, priority: float, item: int) -> None:
        """
        Add an item to the heap with given priority.
        
        Args:
            priority: Priority value (lower = higher priority)
            item: Item to store
        """
        heapq.heappush(self.heap, (priority, item))
        self.size += 1
    
    def pop(self) -> Tuple[float, int]:
        """
        Remove and return the item with highest priority (lowest value).
        
        Returns:
            Tuple of (priority, item)
        """
        if self.is_empty():
            raise IndexError("Heap is empty")
        
        priority, item = heapq.heappop(self.heap)
        self.size -= 1
        return priority, item
    
    def peek(self) -> Tuple[float, int]:
        """
        Return the item with highest priority without removing it.
        
        Returns:
            Tuple of (priority, item)
        """
        if self.is_empty():
            raise IndexError("Heap is empty")
        
        return self.heap[0]
    
    def is_empty(self) -> bool:
        """Check if the heap is empty."""
        return self.size == 0
    
    def __len__(self) -> int:
        """Return the number of items in the heap."""
        return self.size
    
    def __str__(self) -> str:
        """String representation of the heap."""
        return f"BinaryHeap(size={self.size}, items={self.heap})"


class WeightedGraph:
    """
    Weighted graph implementation using adjacency list representation.
    Supports directed and undirected graphs.
    """
    
    def __init__(self, directed: bool = True):
        """
        Initialize a weighted graph.
        
        Args:
            directed: Whether the graph is directed (default: True)
        """
        self.adjacency_list: Dict[int, List[Edge]] = defaultdict(list)
        self.vertices: Set[int] = set()
        self.directed = directed
        self.num_edges = 0
    
    def add_vertex(self, vertex: int) -> None:
        """
        Add a vertex to the graph.
        
        Args:
            vertex: Vertex identifier
        """
        self.vertices.add(vertex)
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []
    
    def add_edge(self, from_vertex: int, to_vertex: int, weight: float) -> None:
        """
        Add an edge to the graph.
        
        Args:
            from_vertex: Source vertex
            to_vertex: Destination vertex
            weight: Edge weight
        """
        self.add_vertex(from_vertex)
        self.add_vertex(to_vertex)
        
        edge = Edge(to_vertex, weight)
        self.adjacency_list[from_vertex].append(edge)
        self.num_edges += 1
        
        # If undirected, add reverse edge
        if not self.directed:
            reverse_edge = Edge(from_vertex, weight)
            self.adjacency_list[to_vertex].append(reverse_edge)
            self.num_edges += 1
    
    def get_neighbors(self, vertex: int) -> List[Edge]:
        """
        Get all neighbors of a vertex.
        
        Args:
            vertex: Vertex identifier
            
        Returns:
            List of edges from the vertex
        """
        return self.adjacency_list.get(vertex, [])
    
    def get_vertices(self) -> List[int]:
        """Get all vertices in the graph."""
        return sorted(list(self.vertices))
    
    def get_num_vertices(self) -> int:
        """Get the number of vertices."""
        return len(self.vertices)
    
    def get_num_edges(self) -> int:
        """Get the number of edges."""
        return self.num_edges
    
    def has_edge(self, from_vertex: int, to_vertex: int) -> bool:
        """
        Check if an edge exists between two vertices.
        
        Args:
            from_vertex: Source vertex
            to_vertex: Destination vertex
            
        Returns:
            True if edge exists, False otherwise
        """
        for edge in self.adjacency_list.get(from_vertex, []):
            if edge.to == to_vertex:
                return True
        return False
    
    def get_edge_weight(self, from_vertex: int, to_vertex: int) -> Optional[float]:
        """
        Get the weight of an edge between two vertices.
        
        Args:
            from_vertex: Source vertex
            to_vertex: Destination vertex
            
        Returns:
            Edge weight if exists, None otherwise
        """
        for edge in self.adjacency_list.get(from_vertex, []):
            if edge.to == to_vertex:
                return edge.weight
        return None
    
    def __str__(self) -> str:
        """String representation of the graph."""
        result = f"WeightedGraph(directed={self.directed}, vertices={len(self.vertices)}, edges={self.num_edges})\n"
        for vertex in sorted(self.vertices):
            neighbors = self.adjacency_list[vertex]
            if neighbors:
                neighbor_str = ", ".join([f"{edge.to}({edge.weight})" for edge in neighbors])
                result += f"  {vertex} -> [{neighbor_str}]\n"
        return result


class DijkstraAlgorithm:
    """
    Implementation of Dijkstra's algorithm for finding shortest paths
    using a binary heap for optimal vertex selection.
    """
    
    def __init__(self, graph: WeightedGraph):
        """
        Initialize Dijkstra's algorithm with a graph.
        
        Args:
            graph: Weighted graph to find shortest paths in
        """
        self.graph = graph
        self.distances: Dict[int, float] = {}
        self.previous: Dict[int, Optional[int]] = {}
        self.visited: Set[int] = set()
    
    def find_shortest_paths(self, start_vertex: int) -> Dict[int, float]:
        """
        Find shortest paths from start_vertex to all other vertices.
        
        Args:
            start_vertex: Starting vertex for shortest path calculation
            
        Returns:
            Dictionary mapping vertex to shortest distance from start_vertex
        """
        # Initialize distances
        self.distances = {vertex: float('inf') for vertex in self.graph.get_vertices()}
        self.distances[start_vertex] = 0.0
        self.previous = {vertex: None for vertex in self.graph.get_vertices()}
        self.visited = set()
        
        # Initialize priority queue (binary heap)
        priority_queue = BinaryHeap()
        priority_queue.push(0.0, start_vertex)
        
        while not priority_queue.is_empty():
            # Get vertex with minimum distance
            current_distance, current_vertex = priority_queue.pop()
            
            # Skip if already processed with a better distance
            if current_vertex in self.visited:
                continue
            
            # Mark as visited
            self.visited.add(current_vertex)
            
            # Update distances to neighbors
            for edge in self.graph.get_neighbors(current_vertex):
                neighbor = edge.to
                edge_weight = edge.weight
                
                if neighbor not in self.visited:
                    new_distance = current_distance + edge_weight
                    
                    # If we found a shorter path, update it
                    if new_distance < self.distances[neighbor]:
                        self.distances[neighbor] = new_distance
                        self.previous[neighbor] = current_vertex
                        priority_queue.push(new_distance, neighbor)
        
        return self.distances
    
    def get_shortest_path(self, start_vertex: int, end_vertex: int) -> Tuple[List[int], float]:
        """
        Get the shortest path from start_vertex to end_vertex.
        
        Args:
            start_vertex: Starting vertex
            end_vertex: Destination vertex
            
        Returns:
            Tuple of (path as list of vertices, total distance)
        """
        # Find all shortest paths if not already computed
        if not self.distances or start_vertex not in self.distances or self.distances[start_vertex] != 0:
            self.find_shortest_paths(start_vertex)
        
        # Reconstruct path
        path = []
        current = end_vertex
        
        while current is not None:
            path.append(current)
            current = self.previous[current]
        
        path.reverse()
        
        # Check if path exists
        if path[0] != start_vertex:
            return [], float('inf')
        
        return path, self.distances[end_vertex]
    
    def get_all_shortest_paths(self, start_vertex: int) -> Dict[int, Tuple[List[int], float]]:
        """
        Get shortest paths from start_vertex to all other vertices.
        
        Args:
            start_vertex: Starting vertex
            
        Returns:
            Dictionary mapping vertex to (path, distance)
        """
        self.find_shortest_paths(start_vertex)
        
        result = {}
        for vertex in self.graph.get_vertices():
            if vertex != start_vertex:
                path, distance = self.get_shortest_path(start_vertex, vertex)
                result[vertex] = (path, distance)
        
        return result


class GraphAlgorithmsModule(BaseModule):
    """Graph Algorithms Module implementation for Dijkstra's algorithm."""
    
    @property
    def name(self) -> str:
        return "graph-algorithms"
    
    @property
    def description(self) -> str:
        return "Graph algorithms: Dijkstra's algorithm with binary heap for shortest paths"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    def add_arguments(self, parser: argparse.ArgumentParser) -> None:
        subparsers = parser.add_subparsers(dest="operation", help="Available operations")
        
        # Dijkstra operation
        dijkstra_parser = subparsers.add_parser("dijkstra", help="Run Dijkstra's algorithm")
        dijkstra_parser.add_argument("--start", type=int, required=True,
                                     help="Starting vertex for shortest path calculation")
        dijkstra_parser.add_argument("--end", type=int, required=False,
                                     help="End vertex (optional, shows path to all vertices if not specified)")
        dijkstra_parser.add_argument("--graph", type=str, required=False,
                                     help="Graph definition as 'v1,v2,weight;v3,v4,weight' (optional)")
        dijkstra_parser.add_argument("--demo", action="store_true",
                                     help="Use demo graph instead of custom graph")
        
        # Graph creation operation
        graph_parser = subparsers.add_parser("create-graph", help="Create and display a graph")
        graph_parser.add_argument("--edges", type=str, required=True,
                                  help="Graph edges as 'v1,v2,weight;v3,v4,weight'")
        graph_parser.add_argument("--directed", action="store_true", default=True,
                                  help="Create directed graph (default: True)")
        graph_parser.add_argument("--undirected", action="store_true",
                                  help="Create undirected graph")
        
        # Demo operation
        demo_parser = subparsers.add_parser("demo", help="Run demo with example graphs")

    def validate_arguments(self, args: argparse.Namespace) -> None:
        if hasattr(args, 'start') and args.start:
            if args.start < 0:
                raise ValueError("Start vertex must be non-negative")
        
        if hasattr(args, 'end') and args.end:
            if args.end < 0:
                raise ValueError("End vertex must be non-negative")
        
        if hasattr(args, 'edges') and args.edges:
            try:
                self._parse_edges(args.edges)
            except Exception as e:
                raise ValueError(f"Invalid edge format: {e}")

    def _parse_edges(self, edges_str: str) -> List[Tuple[int, int, float]]:
        """
        Parse edge string into list of (from, to, weight) tuples.
        
        Args:
            edges_str: String in format "v1,v2,weight;v3,v4,weight"
            
        Returns:
            List of (from_vertex, to_vertex, weight) tuples
        """
        edges = []
        edge_parts = edges_str.split(';')
        
        for edge_part in edge_parts:
            if not edge_part.strip():
                continue
                
            parts = edge_part.split(',')
            if len(parts) != 3:
                raise ValueError(f"Edge must have 3 parts: from,to,weight. Got: {edge_part}")
            
            try:
                from_vertex = int(parts[0].strip())
                to_vertex = int(parts[1].strip())
                weight = float(parts[2].strip())
                edges.append((from_vertex, to_vertex, weight))
            except ValueError as e:
                raise ValueError(f"Invalid edge format in '{edge_part}': {e}")
        
        return edges

    def _create_demo_graph(self) -> WeightedGraph:
        """Create a demo graph for testing."""
        graph = WeightedGraph(directed=True)
        
        # Add edges for a sample graph
        edges = [
            (0, 1, 4), (0, 2, 2), (1, 2, 1), (1, 3, 5),
            (2, 3, 8), (2, 4, 10), (3, 4, 2), (4, 0, 3)
        ]
        
        for from_vertex, to_vertex, weight in edges:
            graph.add_edge(from_vertex, to_vertex, weight)
        
        return graph
    
    def execute(self, args: argparse.Namespace) -> int:
        try:
            self.logger.info("Starting Graph Algorithms module execution")
            print(f"=== {self.name.upper()} ===")
            print(f"Description: {self.description}")
            print(f"Version: {self.version}\n")
            
            operation = getattr(args, 'operation', None)
            
            if operation == "dijkstra":
                return self._execute_dijkstra(args)
            elif operation == "create-graph":
                return self._execute_create_graph(args)
            elif operation == "demo":
                return self._execute_demo()
            else:
                print("Please specify an operation: dijkstra, create-graph, or demo")
                return 1
                
        except Exception as e:
            self.logger.error(f"Error in Graph Algorithms execution: {str(e)}")
            raise ModuleError(self.name, str(e))

    def _execute_dijkstra(self, args: argparse.Namespace) -> int:
        """Execute Dijkstra's algorithm."""
        print("Running Dijkstra's Algorithm...")
        print(f"Start vertex: {args.start}")
        
        # Create graph
        if args.demo:
            graph = self._create_demo_graph()
            print("Using demo graph")
        elif args.graph:
            graph = WeightedGraph(directed=True)
            edges = self._parse_edges(args.graph)
            for from_vertex, to_vertex, weight in edges:
                graph.add_edge(from_vertex, to_vertex, weight)
            print(f"Using custom graph with {len(edges)} edges")
        else:
            graph = self._create_demo_graph()
            print("Using demo graph (no custom graph specified)")
        
        print(f"Graph: {graph.get_num_vertices()} vertices, {graph.get_num_edges()} edges")
        print()
        
        # Validate start vertex
        if args.start not in graph.get_vertices():
            print(f"❌ Error: Start vertex {args.start} not found in graph")
            print(f"Available vertices: {graph.get_vertices()}")
            return 1
        
        # Run Dijkstra's algorithm
        dijkstra = DijkstraAlgorithm(graph)
        
        if args.end is not None:
            # Find path to specific vertex
            if args.end not in graph.get_vertices():
                print(f"❌ Error: End vertex {args.end} not found in graph")
                print(f"Available vertices: {graph.get_vertices()}")
                return 1
            
            path, distance = dijkstra.get_shortest_path(args.start, args.end)
            print(f"Shortest path from {args.start} to {args.end}:")
            
            if distance == float('inf'):
                print("❌ No path exists")
            else:
                print(f"Path: {' -> '.join(map(str, path))}")
                print(f"Distance: {distance}")
        else:
            # Find paths to all vertices
            all_paths = dijkstra.get_all_shortest_paths(args.start)
            print(f"Shortest paths from vertex {args.start} to all other vertices:")
            print("-" * 60)
            
            for vertex in sorted(all_paths.keys()):
                path, distance = all_paths[vertex]
                if distance == float('inf'):
                    print(f"To {vertex}: No path exists")
                else:
                    print(f"To {vertex}: {' -> '.join(map(str, path))} (distance: {distance})")
        
        return 0

    def _execute_create_graph(self, args: argparse.Namespace) -> int:
        """Execute graph creation and display."""
        print("Creating Graph...")
        
        # Parse edges
        edges = self._parse_edges(args.edges)
        print(f"Parsed {len(edges)} edges")
        
        # Create graph
        directed = args.directed and not args.undirected
        graph = WeightedGraph(directed=directed)
        
        for from_vertex, to_vertex, weight in edges:
            graph.add_edge(from_vertex, to_vertex, weight)
        
        print(f"Created {'directed' if directed else 'undirected'} graph:")
        print(f"Vertices: {graph.get_num_vertices()}")
        print(f"Edges: {graph.get_num_edges()}")
        print()
        print("Graph structure:")
        print(graph)
        
        return 0

    def _execute_demo(self) -> int:
        """Execute demo with example graphs."""
        print("=== DEMO: Graph Algorithms ===\n")
        
        # Demo 1: Basic Dijkstra
        print("1. Basic Dijkstra's Algorithm")
        print("-" * 40)
        graph = self._create_demo_graph()
        print("Demo graph:")
        print(graph)
        
        dijkstra = DijkstraAlgorithm(graph)
        start_vertex = 0
        all_paths = dijkstra.get_all_shortest_paths(start_vertex)
        
        print(f"Shortest paths from vertex {start_vertex}:")
        for vertex in sorted(all_paths.keys()):
            path, distance = all_paths[vertex]
            if distance != float('inf'):
                print(f"  To {vertex}: {' -> '.join(map(str, path))} (distance: {distance})")
        print()
        
        # Demo 2: Binary Heap
        print("2. Binary Heap Operations")
        print("-" * 40)
        heap = BinaryHeap()
        test_items = [(5, 1), (2, 2), (8, 3), (1, 4), (3, 5)]
        
        print("Adding items to heap:")
        for priority, item in test_items:
            heap.push(priority, item)
            print(f"  Pushed: priority={priority}, item={item}")
        
        print(f"\nHeap size: {len(heap)}")
        print("Popping items (should be in priority order):")
        while not heap.is_empty():
            priority, item = heap.pop()
            print(f"  Popped: priority={priority}, item={item}")
        print()
        
        # Demo 3: Custom Graph
        print("3. Custom Graph Creation")
        print("-" * 40)
        custom_edges = "0,1,10;1,2,3;2,3,4;0,3,20;1,3,8"
        print(f"Creating graph from: {custom_edges}")
        
        graph2 = WeightedGraph(directed=True)
        edges = self._parse_edges(custom_edges)
        for from_vertex, to_vertex, weight in edges:
            graph2.add_edge(from_vertex, to_vertex, weight)
        
        print("Custom graph:")
        print(graph2)
        
        dijkstra2 = DijkstraAlgorithm(graph2)
        path, distance = dijkstra2.get_shortest_path(0, 3)
        print(f"Shortest path from 0 to 3: {' -> '.join(map(str, path))} (distance: {distance})")
        
        print("\nAll demos completed successfully!")
        return 0


def main():
    """Main entry point for Graph Algorithms Module."""
    module = GraphAlgorithmsModule()
    return module.run()


if __name__ == "__main__":
    exit(main())