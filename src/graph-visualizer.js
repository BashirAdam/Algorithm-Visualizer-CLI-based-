/**
 * Graph Algorithm Visualizer
 */

import { colors, colorize } from './colors.js';

class GraphVisualizer {
  constructor(speed = 500) {
    this.speed = speed;
    this.graph = new Map();
    this.visited = new Set();
  }

  async sleep(ms = this.speed) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }

  addEdge(node1, node2, bidirectional = true) {
    if (!this.graph.has(node1)) {
      this.graph.set(node1, []);
    }
    this.graph.get(node1).push(node2);

    if (bidirectional && node1 !== node2) {
      if (!this.graph.has(node2)) {
        this.graph.set(node2, []);
      }
      this.graph.get(node2).push(node1);
    }
  }

  visualizeStep(node, visitedNodes, currentPath = []) {
    console.clear();
    
    let display = colorize('\n=== Graph Traversal ===\n', colors.brightBlue);
    
    // Display graph structure
    display += colorize('Graph Structure:\n', colors.brightYellow);
    for (const [node, neighbors] of this.graph) {
      const nodeColor = visitedNodes.includes(node) ? colors.brightGreen : colors.cyan;
      const nodeDisplay = colorize(node, nodeColor);
      display += `${nodeDisplay} → [${neighbors.join(', ')}]\n`;
    }

    display += '\n' + colorize('Visited:', colors.green);
    const visitedDisplay = visitedNodes.map(n => colorize(n, colors.brightGreen)).join(' → ');
    display += ` ${visitedDisplay || 'None'}\n`;

    if (currentPath.length > 0) {
      display += '\n' + colorize('Current Path:', colors.yellow);
      const pathDisplay = currentPath.map(n => colorize(n, colors.brightYellow)).join(' → ');
      display += ` ${pathDisplay}\n`;
    }

    if (node) {
      display += '\n' + colorize('Processing:', colors.magenta) + ` ${colorize(node, colors.brightMagenta)}\n`;
    }

    console.log(display);
  }

  async bfs(startNode) {
    console.log(colorize('\n=== Breadth-First Search (BFS) ===\n', colors.brightBlue));
    
    const queue = [startNode];
    const visited = new Set([startNode]);
    const order = [];

    this.visualizeStep(startNode, Array.from(visited));
    await this.sleep();

    while (queue.length > 0) {
      const node = queue.shift();
      order.push(node);

      this.visualizeStep(node, Array.from(visited), order);
      await this.sleep();

      const neighbors = this.graph.get(node) || [];
      for (const neighbor of neighbors) {
        if (!visited.has(neighbor)) {
          visited.add(neighbor);
          queue.push(neighbor);
        }
      }
    }

    console.clear();
    console.log(colorize('\n=== BFS Complete ===\n', colors.brightGreen));
    console.log(colorize('Traversal Order:', colors.yellow));
    console.log(order.map(n => colorize(n, colors.brightGreen)).join(' → '));
    console.log(`\n${colorize('Total nodes visited:', colors.cyan)} ${order.length}\n`);

    return order;
  }

  async dfs(startNode) {
    console.log(colorize('\n=== Depth-First Search (DFS) ===\n', colors.brightBlue));
    
    const visited = new Set();
    const order = [];

    const dfsHelper = async (node, currentPath) => {
      visited.add(node);
      order.push(node);
      currentPath.push(node);

      this.visualizeStep(node, Array.from(visited), currentPath);
      await this.sleep();

      const neighbors = this.graph.get(node) || [];
      for (const neighbor of neighbors) {
        if (!visited.has(neighbor)) {
          await dfsHelper(neighbor, [...currentPath]);
        }
      }
    };

    await dfsHelper(startNode, []);

    console.clear();
    console.log(colorize('\n=== DFS Complete ===\n', colors.brightGreen));
    console.log(colorize('Traversal Order:', colors.yellow));
    console.log(order.map(n => colorize(n, colors.brightGreen)).join(' → '));
    console.log(`\n${colorize('Total nodes visited:', colors.cyan)} ${order.length}\n`);

    return order;
  }

  async dijkstra(startNode) {
    console.log(colorize('\n=== Dijkstra\'s Algorithm ===\n', colors.brightBlue));
    
    const distances = new Map();
    const previous = new Map();
    const visited = new Set();

    // Initialize distances
    for (const node of this.graph.keys()) {
      distances.set(node, Infinity);
      previous.set(node, null);
    }
    distances.set(startNode, 0);

    for (let i = 0; i < this.graph.size; i++) {
      let minNode = null;
      let minDist = Infinity;

      for (const [node, dist] of distances) {
        if (!visited.has(node) && dist < minDist) {
          minNode = node;
          minDist = dist;
        }
      }

      if (minNode === null) break;

      visited.add(minNode);
      this.visualizeStep(minNode, Array.from(visited));
      await this.sleep();

      const neighbors = this.graph.get(minNode) || [];
      for (const neighbor of neighbors) {
        const alt = distances.get(minNode) + 1;
        if (alt < distances.get(neighbor)) {
          distances.set(neighbor, alt);
          previous.set(neighbor, minNode);
        }
      }
    }

    console.clear();
    console.log(colorize('\n=== Dijkstra Complete ===\n', colors.brightGreen));
    console.log(colorize('Shortest Distances from', colors.yellow) + ` ${colorize(startNode, colors.brightYellow)}:\n`);
    
    for (const [node, dist] of distances) {
      const distDisplay = dist === Infinity ? '∞' : dist;
      console.log(`${colorize(node, colors.cyan)}: ${colorize(String(distDisplay), colors.brightCyan)}`);
    }
    console.log();

    return distances;
  }
}

export default GraphVisualizer;
