/**
 * Interactive Demo for Algorithm Visualizer
 */

import SortingVisualizer from './src/sorting-visualizer.js';
import GraphVisualizer from './src/graph-visualizer.js';
import { colorize, colors } from './src/colors.js';

async function main() {
  console.clear();
  console.log(colorize('\n╔════════════════════════════════════════╗', colors.brightBlue));
  console.log(colorize('║   Algorithm Visualizer - Demo         ║', colors.brightBlue));
  console.log(colorize('╚════════════════════════════════════════╝', colors.brightBlue));

  // Sorting Algorithms Demo
  console.log(colorize('\n--- Sorting Algorithms Demo ---\n', colors.brightYellow));

  const sortVisualizer = new SortingVisualizer(30);

  const testArray = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50];

  console.log(colorize('Running: Bubble Sort', colors.cyan));
  await sortVisualizer.bubbleSort([...testArray]);
  await sleep(800);

  console.log(colorize('\nRunning: Insertion Sort', colors.cyan));
  await sortVisualizer.insertionSort([...testArray]);
  await sleep(800);

  console.log(colorize('\nRunning: Selection Sort', colors.cyan));
  await sortVisualizer.selectionSort([...testArray]);
  await sleep(800);

  console.log(colorize('\nRunning: Quick Sort', colors.cyan));
  await sortVisualizer.quickSort([...testArray]);
  await sleep(800);

  // Graph Algorithms Demo
  console.log(colorize('--- Graph Algorithms Demo ---\n', colors.brightYellow));

  const graphVisualizer = new GraphVisualizer(600);

  // Create sample graph
  graphVisualizer.addEdge('A', 'B');
  graphVisualizer.addEdge('A', 'C');
  graphVisualizer.addEdge('B', 'D');
  graphVisualizer.addEdge('B', 'E');
  graphVisualizer.addEdge('C', 'F');
  graphVisualizer.addEdge('D', 'G');
  graphVisualizer.addEdge('E', 'G');

  console.log(colorize('Running: Breadth-First Search', colors.cyan));
  await graphVisualizer.bfs('A');
  await sleep(800);

  const graphVisualizer2 = new GraphVisualizer(600);
  graphVisualizer2.addEdge('A', 'B');
  graphVisualizer2.addEdge('A', 'C');
  graphVisualizer2.addEdge('B', 'D');
  graphVisualizer2.addEdge('B', 'E');
  graphVisualizer2.addEdge('C', 'F');
  graphVisualizer2.addEdge('D', 'G');
  graphVisualizer2.addEdge('E', 'G');

  console.log(colorize('Running: Depth-First Search', colors.cyan));
  await graphVisualizer2.dfs('A');
  await sleep(800);

  const graphVisualizer3 = new GraphVisualizer(600);
  graphVisualizer3.addEdge('A', 'B');
  graphVisualizer3.addEdge('A', 'C');
  graphVisualizer3.addEdge('B', 'D');
  graphVisualizer3.addEdge('B', 'E');
  graphVisualizer3.addEdge('C', 'F');
  graphVisualizer3.addEdge('D', 'G');
  graphVisualizer3.addEdge('E', 'G');

  console.log(colorize('Running: Dijkstra\'s Algorithm', colors.cyan));
  await graphVisualizer3.dijkstra('A');

  console.log(colorize('\n╔════════════════════════════════════════╗', colors.brightGreen));
  console.log(colorize('║     Demo Complete! 🎉                 ║', colors.brightGreen));
  console.log(colorize('╚════════════════════════════════════════╝\n', colors.brightGreen));
}

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

main().catch(console.error);
