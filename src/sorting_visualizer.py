"""Sorting algorithm visualizer with step-by-step output."""

import time
from typing import List, Tuple, Callable
from colors import Colors


class SortingVisualizer:
    """Visualizes sorting algorithms step by step."""
    
    def __init__(self, array: List[int], delay: float = 0.1):
        """
        Initialize the sorting visualizer.
        
        Args:
            array: List of integers to sort
            delay: Delay in seconds between visualization steps
        """
        self.array = array.copy()
        self.original = array.copy()
        self.delay = delay
        self.comparisons = 0
        self.swaps = 0
        self.steps = 0
        self.current_indices = set()
        self.sorted_indices = set()
        
    def display(self, highlight_indices: set = None, message: str = ""):
        """Display the current state of the array with highlighting."""
        if highlight_indices is None:
            highlight_indices = self.current_indices
            
        display_items = []
        for i, num in enumerate(self.array):
            if i in self.sorted_indices:
                display_items.append(Colors.colorize(f"[{num:2d}]", Colors.GREEN))
            elif i in highlight_indices:
                display_items.append(Colors.highlight(f"[{num:2d}]", Colors.BG_YELLOW))
            else:
                display_items.append(f"[{num:2d}]")
        
        display_str = " ".join(display_items)
        print(f"{display_str}")
        
        if message:
            print(Colors.colorize(f"  → {message}", Colors.CYAN))
        
        print(f"  Comparisons: {self.comparisons} | Swaps: {self.swaps} | Steps: {self.steps}")
        print()
        time.sleep(self.delay)
        
    def _swap(self, i: int, j: int):
        """Swap elements and update statistics."""
        self.array[i], self.array[j] = self.array[j], self.array[i]
        self.swaps += 1
        self.steps += 1
        self.current_indices = {i, j}
        
    def _compare(self, i: int, j: int) -> int:
        """Compare elements and update statistics."""
        self.comparisons += 1
        self.steps += 1
        self.current_indices = {i, j}
        return self.array[i] - self.array[j]
    
    def bubble_sort(self, visualize: bool = True) -> Tuple[List[int], dict]:
        """
        Bubble Sort: Compare adjacent elements and swap if needed.
        Time: O(n²) | Space: O(1)
        """
        if visualize:
            print(Colors.colorize("\n=== BUBBLE SORT ===", Colors.BOLD))
            print(f"Original: {self.original}\n")
            self.display(set(), "Initial state")
        
        n = len(self.array)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if self._compare(j, j + 1) > 0:
                    self._swap(j, j + 1)
                    if visualize:
                        self.display(message=f"Swapped {self.array[j+1]} and {self.array[j]}")
                    swapped = True
            
            self.sorted_indices.add(n - i - 1)
            if visualize and swapped:
                self.display(message=f"Pass {i+1} complete")
            
            if not swapped:
                break
        
        if visualize:
            self.display(set(), Colors.colorize("✓ Sorted!", Colors.GREEN))
        
        return self.array, self._get_stats()
    
    def selection_sort(self, visualize: bool = True) -> Tuple[List[int], dict]:
        """
        Selection Sort: Find minimum and move to front.
        Time: O(n²) | Space: O(1)
        """
        if visualize:
            print(Colors.colorize("\n=== SELECTION SORT ===", Colors.BOLD))
            print(f"Original: {self.original}\n")
            self.display(set(), "Initial state")
        
        n = len(self.array)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if self._compare(j, min_idx) < 0:
                    min_idx = j
            
            if min_idx != i:
                self._swap(i, min_idx)
                if visualize:
                    self.display(message=f"Moved {self.array[i]} to position {i}")
            
            self.sorted_indices.add(i)
        
        if visualize:
            self.display(set(), Colors.colorize("✓ Sorted!", Colors.GREEN))
        
        return self.array, self._get_stats()
    
    def insertion_sort(self, visualize: bool = True) -> Tuple[List[int], dict]:
        """
        Insertion Sort: Insert each element into sorted portion.
        Time: O(n²) | Space: O(1)
        """
        if visualize:
            print(Colors.colorize("\n=== INSERTION SORT ===", Colors.BOLD))
            print(f"Original: {self.original}\n")
            self.display(set(), "Initial state")
        
        for i in range(1, len(self.array)):
            key = self.array[i]
            j = i - 1
            
            while j >= 0 and self.array[j] > key:
                self.comparisons += 1
                self.array[j + 1] = self.array[j]
                self.steps += 1
                j -= 1
                if visualize:
                    self.current_indices = {j + 1, j + 2}
                    self.display(message=f"Shifting {self.array[j+1]}")
            
            self.array[j + 1] = key
            self.sorted_indices.add(j + 1)
            if visualize:
                self.display(message=f"Inserted {key} at position {j+1}")
        
        if visualize:
            self.display(set(), Colors.colorize("✓ Sorted!", Colors.GREEN))
        
        return self.array, self._get_stats()
    
    def _get_stats(self) -> dict:
        """Return sorting statistics."""
        return {
            'comparisons': self.comparisons,
            'swaps': self.swaps,
            'steps': self.steps,
            'is_sorted': self.array == sorted(self.original)
        }
