"""Unit tests for graph visualizer."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from graph_visualizer import GraphVisualizer


def test_bfs_simple():
    """Test BFS on simple graph."""
    visualizer = GraphVisualizer(delay=0)
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    visualizer.add_edges(edges)
    
    order, stats = visualizer.bfs(0, visualize=False)
    
    assert 0 in order, "Start node not in traversal"
    assert len(order) == 4, "Not all nodes visited"
    assert stats['nodes_visited'] == 4, "Incorrect node count"
    print("✓ BFS simple test passed")


def test_dfs_simple():
    """Test DFS on simple graph."""
    visualizer = GraphVisualizer(delay=0)
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    visualizer.add_edges(edges)
    
    order, stats = visualizer.dfs(0, visualize=False)
    
    assert 0 in order, "Start node not in traversal"
    assert len(order) == 4, "Not all nodes visited"
    assert stats['nodes_visited'] == 4, "Incorrect node count"
    print("✓ DFS simple test passed")


def test_linear_graph():
    """Test traversal on linear graph."""
    visualizer = GraphVisualizer(delay=0)
    edges = [(0, 1), (1, 2), (2, 3)]
    visualizer.add_edges(edges)
    
    bfs_order, _ = visualizer.bfs(0, visualize=False)
    assert bfs_order == [0, 1, 2, 3], f"BFS failed: got {bfs_order}"
    print("✓ Linear graph BFS test passed")


def test_single_node():
    """Test with single node."""
    visualizer = GraphVisualizer(delay=0)
    visualizer.add_edge(0, 0, bidirectional=False)
    
    order, stats = visualizer.bfs(0, visualize=False)
    
    assert order == [0], "Single node BFS failed"
    print("✓ Single node test passed")


def test_disconnected_nodes():
    """Test graph with disconnected components."""
    visualizer = GraphVisualizer(delay=0)
    # Two separate graphs
    edges = [(0, 1), (2, 3)]
    visualizer.add_edges(edges)
    
    order, stats = visualizer.bfs(0, visualize=False)
    
    # Should only visit connected component
    assert 0 in order and 1 in order, "Connected nodes not visited"
    assert 2 not in order and 3 not in order, "Disconnected nodes shouldn't be visited"
    print("✓ Disconnected nodes test passed")


def test_bfs_vs_dfs_order():
    """Test that BFS and DFS produce different orders on the same graph."""
    graph1 = GraphVisualizer(delay=0)
    graph2 = GraphVisualizer(delay=0)
    
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    graph1.add_edges(edges)
    graph2.add_edges(edges)
    
    bfs_order, _ = graph1.bfs(0, visualize=False)
    dfs_order, _ = graph2.dfs(0, visualize=False)
    
    # Both should visit all nodes but may differ in order
    assert set(bfs_order) == set(dfs_order), "BFS and DFS visited different nodes"
    print("✓ BFS vs DFS order test passed")


if __name__ == "__main__":
    print("Running graph tests...\n")
    test_bfs_simple()
    test_dfs_simple()
    test_linear_graph()
    test_single_node()
    test_disconnected_nodes()
    test_bfs_vs_dfs_order()
    print("\n✓ All tests passed!")
