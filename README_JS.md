# Algorithm Visualizer (CLI-based) - JavaScript Edition

A terminal-based algorithm visualizer built with JavaScript/Node.js. Visualize sorting algorithms and graph traversal in real-time with beautiful ANSI colored output.

## Features

### Sorting Algorithms
- **Bubble Sort** - Compare adjacent elements and swap
- **Insertion Sort** - Build sorted array incrementally
- **Selection Sort** - Find and place minimum elements
- **Quick Sort** - Divide and conquer approach

Each sorting algorithm displays:
- Real-time step-by-step visualization
- Number of comparisons
- Number of swaps
- Colored bar charts

### Graph Traversal Algorithms
- **Breadth-First Search (BFS)** - Level-by-level traversal
- **Depth-First Search (DFS)** - Deep exploration with backtracking
- **Dijkstra's Algorithm** - Shortest path finding

Each graph algorithm shows:
- Current node being processed
- Visited nodes
- Graph structure
- Final traversal order or distances

### ANSI Color Support
Beautiful terminal output with:
- Colored progress bars
- Highlighted elements during processing
- Distinct colors for different algorithm states
- Clear visual feedback

## Installation

```bash
npm install
```

## Usage

### Run the Demo
```bash
npm run demo
```

### Run Tests
```bash
npm test
```

### Use as a Module
```javascript
import SortingVisualizer from './src/sorting-visualizer.js';
import GraphVisualizer from './src/graph-visualizer.js';

// Sorting example
const visualizer = new SortingVisualizer(50);
const arr = [64, 34, 25, 12, 22];
await visualizer.bubbleSort(arr);

// Graph example
const graph = new GraphVisualizer(500);
graph.addEdge('A', 'B');
graph.addEdge('B', 'C');
await graph.bfs('A');
```

## Project Structure

```
src/
├── colors.js              # ANSI color utilities
├── sorting-visualizer.js  # Sorting algorithm implementations
├── graph-visualizer.js    # Graph algorithm implementations
└── main.js               # Main module exports

tests/
└── test.js               # Test suite

demo.js                    # Interactive demo
package.json              # Project configuration
README.md                 # This file
```

## Performance Analysis

Each algorithm tracks:
- **Comparisons** - Number of element comparisons
- **Swaps** - Number of element exchanges (sorting only)
- **Time Complexity** - Theoretical analysis
- **Space Complexity** - Memory requirements

## Learning Resources

This visualizer helps understand:
- How algorithms progress step by step
- Comparison of algorithm efficiency
- Visual representation of data structures
- Real-world algorithm behavior

## License

MIT
