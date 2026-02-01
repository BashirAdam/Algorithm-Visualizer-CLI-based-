/**
 * Sorting Algorithm Visualizer
 */

import { colors, colorize, createBar } from './colors.js';

class SortingVisualizer {
  constructor(speed = 100) {
    this.speed = speed;
    this.comparisons = 0;
    this.swaps = 0;
  }

  async sleep(ms = this.speed) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }

  async visualizeArray(arr, highlightIndices = []) {
    console.clear();
    let visualization = '';
    const maxVal = Math.max(...arr);

    for (let i = 0; i < arr.length; i++) {
      const bar = createBar(arr[i], maxVal, 10, colors.cyan);
      let barDisplay = `${bar} ${colorize(String(arr[i]).padStart(3), colors.yellow)}`;

      if (highlightIndices.includes(i)) {
        barDisplay = colorize(barDisplay, colors.brightRed);
      }

      visualization += barDisplay + '  ';
      if ((i + 1) % 5 === 0) visualization += '\n';
    }

    console.log(visualization);
    console.log(`\n${colorize('Comparisons:', colors.green)} ${this.comparisons} | ${colorize('Swaps:', colors.green)} ${this.swaps}`);
    await this.sleep();
  }

  async bubbleSort(arr) {
    console.log(colorize('\n=== Bubble Sort ===\n', colors.brightBlue));
    this.comparisons = 0;
    this.swaps = 0;

    const n = arr.length;
    for (let i = 0; i < n; i++) {
      for (let j = 0; j < n - i - 1; j++) {
        this.comparisons++;
        if (arr[j] > arr[j + 1]) {
          [arr[j], arr[j + 1]] = [arr[j + 1], arr[j]];
          this.swaps++;
        }
        await this.visualizeArray(arr, [j, j + 1]);
      }
    }

    await this.visualizeArray(arr);
    console.log(colorize('✓ Sorting complete!\n', colors.brightGreen));
    return arr;
  }

  async insertionSort(arr) {
    console.log(colorize('\n=== Insertion Sort ===\n', colors.brightBlue));
    this.comparisons = 0;
    this.swaps = 0;

    for (let i = 1; i < arr.length; i++) {
      const key = arr[i];
      let j = i - 1;

      while (j >= 0 && arr[j] > key) {
        this.comparisons++;
        arr[j + 1] = arr[j];
        this.swaps++;
        j--;
      }
      arr[j + 1] = key;
      await this.visualizeArray(arr, [j + 1]);
    }

    await this.visualizeArray(arr);
    console.log(colorize('✓ Sorting complete!\n', colors.brightGreen));
    return arr;
  }

  async selectionSort(arr) {
    console.log(colorize('\n=== Selection Sort ===\n', colors.brightBlue));
    this.comparisons = 0;
    this.swaps = 0;

    for (let i = 0; i < arr.length - 1; i++) {
      let minIdx = i;

      for (let j = i + 1; j < arr.length; j++) {
        this.comparisons++;
        if (arr[j] < arr[minIdx]) {
          minIdx = j;
        }
      }

      if (minIdx !== i) {
        [arr[i], arr[minIdx]] = [arr[minIdx], arr[i]];
        this.swaps++;
      }
      await this.visualizeArray(arr, [i, minIdx]);
    }

    await this.visualizeArray(arr);
    console.log(colorize('✓ Sorting complete!\n', colors.brightGreen));
    return arr;
  }

  async quickSort(arr, low = 0, high = arr.length - 1) {
    if (low === high) {
      return;
    }

    if (low === 0) {
      console.log(colorize('\n=== Quick Sort ===\n', colors.brightBlue));
      this.comparisons = 0;
      this.swaps = 0;
    }

    if (low < high) {
      const pi = await this.partition(arr, low, high);
      await this.quickSort(arr, low, pi - 1);
      await this.quickSort(arr, pi + 1, high);
    }

    if (low === 0) {
      await this.visualizeArray(arr);
      console.log(colorize('✓ Sorting complete!\n', colors.brightGreen));
    }
  }

  async partition(arr, low, high) {
    const pivot = arr[high];
    let i = low - 1;

    for (let j = low; j < high; j++) {
      this.comparisons++;
      if (arr[j] < pivot) {
        i++;
        [arr[i], arr[j]] = [arr[j], arr[i]];
        this.swaps++;
      }
    }
    [arr[i + 1], arr[high]] = [arr[high], arr[i + 1]];
    this.swaps++;

    await this.visualizeArray(arr, [i + 1]);
    return i + 1;
  }
}

export default SortingVisualizer;
