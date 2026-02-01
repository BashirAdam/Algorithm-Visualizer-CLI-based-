# Quick Start Guide

## Getting Started

### Prerequisites
- Python 3.7 or higher
- A terminal with ANSI color support (Windows 10+, macOS, Linux)

### Running the Interactive Visualizer

```bash
python src/main.py
```

This opens an interactive menu where you can:
- Choose sorting algorithms to visualize
- Explore graph traversal algorithms
- Compare algorithm performance
- Input custom data or use random arrays

### Running Demonstrations

Quick visual demos of sorting and graph algorithms:

```bash
python demo.py
```

### Running Tests

Verify everything works correctly:

```bash
python tests/test_sorting.py
python tests/test_graphs.py
```

## Using VS Code Tasks

If you have the project open in VS Code, you can use built-in tasks:

1. **Run Algorithm Visualizer** - `Ctrl+Shift+B` (or Tasks: Run Task)
2. **Run Sorting Tests** - Run individual test files
3. **Run All Tests** - Execute all test suites

## Example Usage in Python

### Visualize Bubble Sort
```python
from src.sorting_visualizer import SortingVisualizer

array = [64, 34, 25, 12, 22, 11, 90]
visualizer = SortingVisualizer(array, delay=0.1)
result, stats = visualizer.bubble_sort()

print(f"Sorted: {result}")
print(f"Comparisons: {stats['comparisons']}")
print(f"Swaps: {stats['swaps']}")
```

### Visualize Graph Traversal
```python
from src.graph_visualizer import GraphVisualizer

graph = GraphVisualizer()
graph.add_edges([(0, 1), (0, 2), (1, 3), (2, 3)])

bfs_order, _ = graph.bfs(0)
dfs_order, _ = graph.dfs(0)

print(f"BFS: {bfs_order}")
print(f"DFS: {dfs_order}")
```

## Features

✓ **Bubble Sort** - O(n²) comparison sort with detailed visualization
✓ **Selection Sort** - Find minimum and place in correct position
✓ **Insertion Sort** - Build sorted array incrementally
✓ **BFS** - Level-order graph traversal
✓ **DFS** - Depth-first graph exploration
✓ **ANSI Colors** - Rich terminal output with color coding
✓ **Statistics Tracking** - Compare operations across algorithms
✓ **Custom Input** - Use your own data or random generation
✓ **Unit Tests** - Comprehensive test coverage

## Color Legend

| Color | Meaning |
|-------|---------|
| 🟩 Green | Sorted elements / Visited nodes |
| 🟨 Yellow | Currently processing / Comparing |
| 🔵 Cyan | Status messages and info |
| 🔴 Red | Error messages |

## Troubleshooting

**Colors not showing?**
- Update your terminal to support ANSI colors
- On Windows, use Windows Terminal (not Command Prompt)
- On older systems, try using Windows Terminal or upgrade PowerShell

**Slow performance?**
- Reduce animation delay: `SortingVisualizer(array, delay=0.01)`
- Use smaller arrays for faster visualization
- Set `visualize=False` to skip animation

**Tests failing?**
- Ensure you're using Python 3.7+
- Check that all files are in the correct directories
- Run tests from the project root directory

## Next Steps

1. Run `python src/main.py` to explore the interactive menu
2. Try `python demo.py` for a quick demonstration
3. Examine the source code in `src/` to understand implementations
4. Modify array sizes and delays to see performance differences
5. Add new algorithms to the visualizer!

## Learning Path

1. **Understand Bubble Sort** - Simplest algorithm, easiest to follow
2. **Study Selection Sort** - Compare with bubble sort
3. **Learn Insertion Sort** - More efficient for nearly-sorted data
4. **Explore BFS** - Understand breadth-first exploration
5. **Master DFS** - Learn depth-first search strategy
6. **Compare Performance** - Use the comparison feature

Happy learning! 🎓
