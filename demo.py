"""Quick demo of the algorithm visualizer."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from colors import Colors
from sorting_visualizer import SortingVisualizer
from graph_visualizer import GraphVisualizer


def demo_sorting():
    """Quick sorting demonstration."""
    print(Colors.colorize("\n" + "=" * 60, Colors.BLUE))
    print(Colors.colorize("QUICK SORTING DEMO", Colors.BOLD))
    print(Colors.colorize("=" * 60 + "\n", Colors.BLUE))
    
    array = [38, 27, 43, 3, 9, 82, 10]
    print(f"Array to sort: {array}\n")
    
    # Bubble Sort
    visualizer = SortingVisualizer(array, delay=0.05)
    result, stats = visualizer.bubble_sort(visualize=True)


def demo_graph():
    """Quick graph traversal demonstration."""
    print(Colors.colorize("\n" + "=" * 60, Colors.BLUE))
    print(Colors.colorize("QUICK GRAPH DEMO", Colors.BOLD))
    print(Colors.colorize("=" * 60 + "\n", Colors.BLUE))
    
    graph = GraphVisualizer(delay=0.2)
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (3, 6), (5, 6)]
    graph.add_edges(edges)
    
    print(Colors.colorize("Graph structure:", Colors.CYAN))
    graph.display_graph()
    
    print(Colors.colorize("\nBFS Traversal from node 0:", Colors.BOLD))
    bfs_order, _ = graph.bfs(0, visualize=True)
    
    print(Colors.colorize("\nDFS Traversal from node 0:", Colors.BOLD))
    dfs_order, _ = graph.dfs(0, visualize=True)
    
    print(Colors.colorize("\nComparison:", Colors.CYAN))
    print(f"  BFS visits in order: {' → '.join(str(x) for x in bfs_order)}")
    print(f"  DFS visits in order: {' → '.join(str(x) for x in dfs_order)}")
    print()


if __name__ == "__main__":
    demo_sorting()
    demo_graph()
    print(Colors.colorize("✓ Demo complete! Run 'python src/main.py' for interactive menu.", Colors.GREEN))
