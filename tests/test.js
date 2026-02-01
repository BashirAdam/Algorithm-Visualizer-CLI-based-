/**
 * Test Suite for Algorithm Visualizer
 */

import SortingVisualizer from '../src/sorting-visualizer.js';
import GraphVisualizer from '../src/graph-visualizer.js';
import { colorize, colors } from '../src/colors.js';

async function testSorting() {
  console.log(colorize('\n=== Testing Sorting Algorithms ===\n', colors.brightCyan));

  const visualizer = new SortingVisualizer(10);

  // Test Bubble Sort
  const arr1 = [5, 2, 8, 1, 9];
  const sorted1 = await visualizer.bubbleSort([...arr1]);
  const isSorted1 = isSorted(sorted1);
  console.log(`Bubble Sort: ${isSorted1 ? colorize('✓ PASS', colors.brightGreen) : colorize('✗ FAIL', colors.brightRed)}`);

  // Test Insertion Sort
  const arr2 = [5, 2, 8, 1, 9];
  const sorted2 = await visualizer.insertionSort([...arr2]);
  const isSorted2 = isSorted(sorted2);
  console.log(`Insertion Sort: ${isSorted2 ? colorize('✓ PASS', colors.brightGreen) : colorize('✗ FAIL', colors.brightRed)}`);

  // Test Selection Sort
  const arr3 = [5, 2, 8, 1, 9];
  const sorted3 = await visualizer.selectionSort([...arr3]);
  const isSorted3 = isSorted(sorted3);
  console.log(`Selection Sort: ${isSorted3 ? colorize('✓ PASS', colors.brightGreen) : colorize('✗ FAIL', colors.brightRed)}`);

  // Test Quick Sort
  const arr4 = [5, 2, 8, 1, 9];
  await visualizer.quickSort([...arr4]);
  const sorted4 = arr4;
  const isSorted4 = isSorted(sorted4);
  console.log(`Quick Sort: ${isSorted4 ? colorize('✓ PASS', colors.brightGreen) : colorize('✗ FAIL', colors.brightRed)}`);
}

async function testGraphTraversal() {
  console.log(colorize('\n=== Testing Graph Traversal ===\n', colors.brightCyan));

  const visualizer = new GraphVisualizer(100);

  // Create a simple graph
  visualizer.addEdge('A', 'B');
  visualizer.addEdge('A', 'C');
  visualizer.addEdge('B', 'D');
  visualizer.addEdge('C', 'D');

  // Test BFS
  const bfsResult = await visualizer.bfs('A');
  const bfsValid = bfsResult.length === 4 && bfsResult[0] === 'A';
  console.log(`BFS: ${bfsValid ? colorize('✓ PASS', colors.brightGreen) : colorize('✗ FAIL', colors.brightRed)}`);

  // Reset visualizer
  const visualizer2 = new GraphVisualizer(100);
  visualizer2.addEdge('A', 'B');
  visualizer2.addEdge('A', 'C');
  visualizer2.addEdge('B', 'D');
  visualizer2.addEdge('C', 'D');

  // Test DFS
  const dfsResult = await visualizer2.dfs('A');
  const dfsValid = dfsResult.length === 4 && dfsResult[0] === 'A';
  console.log(`DFS: ${dfsValid ? colorize('✓ PASS', colors.brightGreen) : colorize('✗ FAIL', colors.brightRed)}`);

  // Test Dijkstra
  const visualizer3 = new GraphVisualizer(100);
  visualizer3.addEdge('A', 'B');
  visualizer3.addEdge('A', 'C');
  visualizer3.addEdge('B', 'D');
  visualizer3.addEdge('C', 'D');

  const dijkstraResult = await visualizer3.dijkstra('A');
  const dijkstraValid = dijkstraResult.get('A') === 0 && dijkstraResult.get('B') === 1;
  console.log(`Dijkstra: ${dijkstraValid ? colorize('✓ PASS', colors.brightGreen) : colorize('✗ FAIL', colors.brightRed)}`);
}

function isSorted(arr) {
  for (let i = 0; i < arr.length - 1; i++) {
    if (arr[i] > arr[i + 1]) {
      return false;
    }
  }
  return true;
}

async function runTests() {
  console.log(colorize('\n╔════════════════════════════════════════╗', colors.brightBlue));
  console.log(colorize('║  Algorithm Visualizer - Test Suite    ║', colors.brightBlue));
  console.log(colorize('╚════════════════════════════════════════╝', colors.brightBlue));

  await testSorting();
  await testGraphTraversal();

  console.log(colorize('\n✓ All tests completed!\n', colors.brightGreen));
}

runTests().catch(console.error);
