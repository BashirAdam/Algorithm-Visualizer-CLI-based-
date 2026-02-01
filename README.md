# Algorithm Visualizer (CLI-based)

A terminal-based tool for visualizing common algorithms with ANSI color output. Perfect for learning and understanding how algorithms work step-by-step.

## Features

### Sorting Algorithms
- **Bubble Sort** - Simple comparison-based sort: O(n²) time
- **Selection Sort** - Find minimum and place: O(n²) time
- **Insertion Sort** - Build sorted array incrementally: O(n²) time

Each algorithm shows:
- Current comparison/swap operations (highlighted)
- Sorted elements in green
- Real-time statistics (comparisons, swaps, steps)
- Step-by-step visualization with delays

### Graph Traversal
- **Breadth-First Search (BFS)** - Level-by-level exploration: O(V + E) time
- **Depth-First Search (DFS)** - Deep exploration then backtrack: O(V + E) time

Features:
- Visual representation of graph adjacency list
- Node discovery and visit tracking
- Queue/Stack state display
- Traversal order output

### Additional Features
- **Compare Sorting Algorithms** - Run multiple algorithms on the same data
- **Custom Array Input** - Enter your own data or generate random arrays
- **Animated Visualization** - ANSI color-coded output with adjustable delays
- **Performance Statistics** - Track comparisons, swaps, and steps

## Project Structure

```
Algorithm Visualizer/
├── src/
│   ├── main.py                 # CLI interface and main menu
│   ├── colors.py               # ANSI color utilities
│   ├── sorting_visualizer.py   # Sorting algorithm implementations
│   └── graph_visualizer.py     # Graph traversal implementations
├── tests/
│   ├── test_sorting.py         # Sorting algorithm tests
│   └── test_graphs.py          # Graph algorithm tests
└── README.md                   # This file
```

## Installation

### Requirements
- Python 3.7+
- Terminal with ANSI color support (most modern terminals)

### Setup

1. Clone or download the project
2. Navigate to the project directory
3. No external dependencies required!

## Usage

### Running the Visualizer

```bash
python src/main.py
```

This opens the interactive menu with options for:
1. Sorting Algorithms
2. Graph Traversal
3. Algorithm Comparison
4. Exit

### Running Tests

Run all tests:
```bash
python tests/test_sorting.py
python tests/test_graphs.py
```

### Quick Examples

#### Custom Sorting Demo
```python
from src.sorting_visualizer import SortingVisualizer

array = [64, 34, 25, 12, 22, 11, 90]
visualizer = SortingVisualizer(array, delay=0.1)
result, stats = visualizer.bubble_sort(visualize=True)

print(f"Comparisons: {stats['comparisons']}")
print(f"Swaps: {stats['swaps']}")
```

#### Custom Graph Demo
```python
from src.graph_visualizer import GraphVisualizer

graph = GraphVisualizer(delay=0.2)
graph.add_edges([(0, 1), (0, 2), (1, 3), (2, 3)])

order, stats = graph.bfs(0, visualize=True)
print(f"Traversal order: {order}")
```

## Algorithm Complexity

### Sorting Algorithms

| Algorithm | Time (Best) | Time (Avg) | Time (Worst) | Space | Stable |
|-----------|------------|-----------|------------|-------|--------|
| Bubble    | O(n)      | O(n²)     | O(n²)      | O(1)  | Yes    |
| Selection | O(n²)     | O(n²)     | O(n²)      | O(1)  | No     |
| Insertion | O(n)      | O(n²)     | O(n²)      | O(1)  | Yes    |

### Graph Algorithms

| Algorithm | Time    | Space | Notes |
|-----------|---------|-------|-------|
| BFS       | O(V+E)  | O(V)  | Queue-based, level-order |
| DFS       | O(V+E)  | O(V)  | Recursive, uses call stack |

## Color Legend

- 🟨 **Yellow** - Currently comparing/processing
- 🟩 **Green** - Sorted/visited
- 🔵 **Cyan** - Status messages and info
- 🔴 **Red** - Error messages

## Learning Benefits

Through this visualizer, you can understand:

1. **Comparison Operations** - How many times elements are compared
2. **Swap Operations** - How elements move to reach sorted state
3. **Time Complexity** - Observable performance differences
4. **Graph Traversal** - How different search strategies explore nodes
5. **Algorithm Characteristics** - Stability, space usage, and efficiency

## Customization

### Adjusting Animation Speed
```python
# Slow visualization (0.5 seconds between steps)
visualizer = SortingVisualizer(array, delay=0.5)

# Fast visualization (0.01 seconds between steps)
visualizer = SortingVisualizer(array, delay=0.01)

# No visualization (instant)
visualizer = SortingVisualizer(array, delay=0)
```

### Custom Graphs
```python
graph = GraphVisualizer()
graph.add_edges([
    (0, 1), (0, 2),
    (1, 3), (2, 3),
    (3, 4), (4, 5)
])

graph.bfs(0, visualize=True)
graph.dfs(0, visualize=True)
```

## Limitations

- Terminal must support ANSI color codes
- Large arrays (>50 elements) may produce cluttered output
- Recursive DFS is limited by Python's recursion depth
- Colors may not display correctly on older terminals

## Future Enhancements

- [ ] Quick Sort and Merge Sort
- [ ] Tree traversal (in-order, pre-order, post-order)
- [ ] Dijkstra's algorithm visualization
- [ ] Pathfinding algorithms (A*)
- [ ] Longer animation sequences with pauses
- [ ] Color themes and customization
- [ ] Export visualizations to file
- [ ] Interactive step-through mode

## Skills Demonstrated

- **Data Structures**: Arrays, Graphs, Queues, Stacks
- **Algorithms**: Sorting, Graph Traversal, Search
- **Programming**: Python, Object-oriented design, Recursion
- **Software Engineering**: Modular code, Testing, Documentation
- **Performance Analysis**: Time/Space Complexity, Empirical testing

## License

Educational use - feel free to modify and learn!

## Author

Algorithm Visualizer - Created for learning algorithm concepts interactively.
