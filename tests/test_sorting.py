"""Unit tests for sorting visualizer."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from sorting_visualizer import SortingVisualizer


def test_bubble_sort():
    """Test bubble sort correctness."""
    array = [64, 34, 25, 12, 22, 11, 90]
    visualizer = SortingVisualizer(array, delay=0)
    result, stats = visualizer.bubble_sort(visualize=False)
    
    assert result == sorted(array), "Bubble sort failed"
    assert stats['is_sorted'], "Array not properly sorted"
    print("✓ Bubble Sort test passed")


def test_selection_sort():
    """Test selection sort correctness."""
    array = [64, 34, 25, 12, 22, 11, 90]
    visualizer = SortingVisualizer(array, delay=0)
    result, stats = visualizer.selection_sort(visualize=False)
    
    assert result == sorted(array), "Selection sort failed"
    assert stats['is_sorted'], "Array not properly sorted"
    print("✓ Selection Sort test passed")


def test_insertion_sort():
    """Test insertion sort correctness."""
    array = [64, 34, 25, 12, 22, 11, 90]
    visualizer = SortingVisualizer(array, delay=0)
    result, stats = visualizer.insertion_sort(visualize=False)
    
    assert result == sorted(array), "Insertion sort failed"
    assert stats['is_sorted'], "Array not properly sorted"
    print("✓ Insertion Sort test passed")


def test_single_element():
    """Test with single element."""
    array = [42]
    visualizer = SortingVisualizer(array, delay=0)
    result, stats = visualizer.bubble_sort(visualize=False)
    
    assert result == [42], "Single element sort failed"
    print("✓ Single element test passed")


def test_already_sorted():
    """Test with already sorted array."""
    array = [1, 2, 3, 4, 5]
    visualizer = SortingVisualizer(array, delay=0)
    result, stats = visualizer.bubble_sort(visualize=False)
    
    assert result == [1, 2, 3, 4, 5], "Already sorted array failed"
    print("✓ Already sorted test passed")


def test_reverse_sorted():
    """Test with reverse sorted array."""
    array = [5, 4, 3, 2, 1]
    visualizer = SortingVisualizer(array, delay=0)
    result, stats = visualizer.bubble_sort(visualize=False)
    
    assert result == [1, 2, 3, 4, 5], "Reverse sorted array failed"
    print("✓ Reverse sorted test passed")


if __name__ == "__main__":
    print("Running sorting tests...\n")
    test_bubble_sort()
    test_selection_sort()
    test_insertion_sort()
    test_single_element()
    test_already_sorted()
    test_reverse_sorted()
    print("\n✓ All tests passed!")
