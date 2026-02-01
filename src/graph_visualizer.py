"""Graph algorithm visualizer for traversal algorithms."""

import time
from collections import deque, defaultdict
from typing import Dict, List, Set, Tuple
from colors import Colors


class GraphVisualizer:
    """Visualizes graph algorithms like BFS and DFS."""
    
    def __init__(self, delay: float = 0.3):
        """
        Initialize the graph visualizer.
        
        Args:
            delay: Delay in seconds between visualization steps
        """
        self.graph = defaultdict(list)
        self.delay = delay
        self.visited = set()
        self.traversal_order = []
        self.step_count = 0
        
    def add_edge(self, u, v, bidirectional: bool = True):
        """Add an edge to the graph."""
        self.graph[u].append(v)
        if bidirectional:
            self.graph[v].append(u)
    
    def add_edges(self, edges: List[Tuple]):
        """Add multiple edges at once."""
        for u, v in edges:
            self.add_edge(u, v)
    
    def display_graph(self, message: str = ""):
        """Display current graph state."""
        print(Colors.colorize(message, Colors.CYAN))
        for node in sorted(self.graph.keys()):
            neighbors = [str(n) for n in sorted(self.graph[node])]
            print(f"  Node {node}: {' → '.join(neighbors) if neighbors else '(no neighbors)'}")
        print()
    
    def _display_step(self, node, current: set, visited: set, queue_or_stack=None, 
                     traversal: List = None, label: str = ""):
        """Display a traversal step."""
        self.step_count += 1
        
        queue_str = ""
        if queue_or_stack:
            queue_str = f" | Queue/Stack: {queue_or_stack}"
        
        traversal_str = ""
        if traversal:
            traversal_str = f" | Order: {' → '.join(str(x) for x in traversal)}"
        
        status_parts = []
        for node_id in sorted(self.graph.keys()):
            if node_id in visited:
                status_parts.append(Colors.colorize(f"{node_id}(✓)", Colors.GREEN))
            elif node_id in current:
                status_parts.append(Colors.highlight(f"{node_id}", Colors.BG_YELLOW))
            else:
                status_parts.append(str(node_id))
        
        print(f"Step {self.step_count}: {' '.join(status_parts)}{queue_str}{traversal_str}")
        if label:
            print(f"  → {Colors.colorize(label, Colors.CYAN)}")
        print()
        time.sleep(self.delay)
    
    def bfs(self, start, visualize: bool = True) -> Tuple[List, dict]:
        """
        Breadth-First Search: Explore neighbors level by level.
        Time: O(V + E) | Space: O(V)
        """
        if visualize:
            print(Colors.colorize("\n=== BREADTH-FIRST SEARCH (BFS) ===", Colors.BOLD))
            self.display_graph(f"Starting from node {Colors.colorize(str(start), Colors.YELLOW)}")
        
        self.visited = set()
        self.traversal_order = []
        self.step_count = 0
        queue = deque([start])
        self.visited.add(start)
        
        if visualize:
            self._display_step(start, {start}, self.visited, list(queue), [], 
                             f"Enqueue node {start}")
        
        while queue:
            node = queue.popleft()
            self.traversal_order.append(node)
            
            if visualize:
                self._display_step(node, {node}, self.visited, list(queue), 
                                 self.traversal_order, f"Visit node {node}")
            
            for neighbor in sorted(self.graph[node]):
                if neighbor not in self.visited:
                    self.visited.add(neighbor)
                    queue.append(neighbor)
                    if visualize:
                        self._display_step(neighbor, {neighbor}, self.visited, 
                                         list(queue), self.traversal_order,
                                         f"Discover neighbor {neighbor}")
        
        if visualize:
            result_str = Colors.colorize(" → ".join(str(x) for x in self.traversal_order), 
                                        Colors.GREEN)
            print(Colors.colorize(f"✓ BFS Complete! Order: {result_str}", Colors.GREEN))
            print()
        
        return self.traversal_order, self._get_stats()
    
    def dfs(self, start, visualize: bool = True) -> Tuple[List, dict]:
        """
        Depth-First Search: Explore as far as possible along each branch.
        Time: O(V + E) | Space: O(V)
        """
        if visualize:
            print(Colors.colorize("\n=== DEPTH-FIRST SEARCH (DFS) ===", Colors.BOLD))
            self.display_graph(f"Starting from node {Colors.colorize(str(start), Colors.YELLOW)}")
        
        self.visited = set()
        self.traversal_order = []
        self.step_count = 0
        
        def _dfs_recursive(node, stack):
            if node in self.visited:
                return
            
            self.visited.add(node)
            self.traversal_order.append(node)
            
            if visualize:
                self._display_step(node, {node}, self.visited, stack,
                                 self.traversal_order, f"Visit node {node}")
            
            for neighbor in sorted(self.graph[node]):
                if neighbor not in self.visited:
                    stack.append(neighbor)
                    if visualize:
                        self._display_step(neighbor, {neighbor}, self.visited,
                                         stack, self.traversal_order,
                                         f"Discover neighbor {neighbor}")
                    _dfs_recursive(neighbor, stack)
        
        _dfs_recursive(start, [start])
        
        if visualize:
            result_str = Colors.colorize(" → ".join(str(x) for x in self.traversal_order),
                                        Colors.GREEN)
            print(Colors.colorize(f"✓ DFS Complete! Order: {result_str}", Colors.GREEN))
            print()
        
        return self.traversal_order, self._get_stats()
    
    def _get_stats(self) -> dict:
        """Return traversal statistics."""
        return {
            'nodes_visited': len(self.visited),
            'traversal_order': self.traversal_order.copy(),
            'steps': self.step_count
        }
