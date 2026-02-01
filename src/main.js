/**
 * Main entry point for the Algorithm Visualizer
 */

import SortingVisualizer from './sorting-visualizer.js';
import GraphVisualizer from './graph-visualizer.js';
import { colorize, colors } from './colors.js';

export async function runSortingDemo() {
  const visualizer = new SortingVisualizer(50);
  
  // Test arrays
  const testArray1 = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50];
  const testArray2 = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50];
  const testArray3 = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50];
  const testArray4 = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50];

  await visualizer.bubbleSort([...testArray1]);
  await new Promise(resolve => setTimeout(resolve, 1000));

  await visualizer.insertionSort([...testArray2]);
  await new Promise(resolve => setTimeout(resolve, 1000));

  await visualizer.selectionSort([...testArray3]);
  await new Promise(resolve => setTimeout(resolve, 1000));

  await visualizer.quickSort([...testArray4]);
  await new Promise(resolve => setTimeout(resolve, 1000));
}

export async function runGraphDemo() {
  const visualizer = new GraphVisualizer(800);

  // Create a sample graph
  visualizer.addEdge('A', 'B');
  visualizer.addEdge('A', 'C');
  visualizer.addEdge('B', 'D');
  visualizer.addEdge('B', 'E');
  visualizer.addEdge('C', 'F');
  visualizer.addEdge('D', 'G');
  visualizer.addEdge('E', 'G');

  await visualizer.bfs('A');
  await new Promise(resolve => setTimeout(resolve, 1000));

  await visualizer.dfs('A');
  await new Promise(resolve => setTimeout(resolve, 1000));

  await visualizer.dijkstra('A');
  await new Promise(resolve => setTimeout(resolve, 1000));
}

export { SortingVisualizer, GraphVisualizer, colors, colorize };
