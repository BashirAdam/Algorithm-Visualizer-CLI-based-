"""Main CLI interface for algorithm visualizer."""

import sys
import random
from typing import List
from colors import Colors
from sorting_visualizer import SortingVisualizer
from graph_visualizer import GraphVisualizer


def print_header(title: str):
    """Print a formatted header."""
    border = "=" * 60
    print(Colors.colorize(border, Colors.BLUE))
    print(Colors.colorize(f"  {title}", Colors.BOLD))
    print(Colors.colorize(border, Colors.BLUE))
    print()


def print_menu():
    """Display main menu."""
    print_header("ALGORITHM VISUALIZER")
    
    options = [
        ("1", "Sorting Algorithms (Bubble, Selection, Insertion)"),
        ("2", "Graph Traversal (BFS & DFS)"),
        ("3", "Compare Sorting Algorithms"),
        ("4", "Exit"),
    ]
    
    for key, desc in options:
        print(f"  {Colors.colorize(key, Colors.YELLOW)} → {desc}")
    print()


def sorting_menu():
    """Display sorting algorithms menu."""
    print_header("SORTING ALGORITHMS")
    
    print("Choose a sorting algorithm:")
    print(f"  {Colors.colorize('1', Colors.YELLOW)} → Bubble Sort")
    print(f"  {Colors.colorize('2', Colors.YELLOW)} → Selection Sort")
    print(f"  {Colors.colorize('3', Colors.YELLOW)} → Insertion Sort")
    print(f"  {Colors.colorize('4', Colors.YELLOW)} → Back to Menu")
    print()


def get_array_input() -> List[int]:
    """Get array input from user."""
    print(f"\n{Colors.colorize('Array Input Options:', Colors.CYAN)}")
    print("  1 → Generate random array (10 elements)")
    print("  2 → Generate random array (custom size)")
    print("  3 → Enter custom array")
    
    choice = input(f"\n{Colors.colorize('Choose (1-3):', Colors.YELLOW)} ").strip()
    
    if choice == "1":
        return [random.randint(1, 100) for _ in range(10)]
    elif choice == "2":
        try:
            size = int(input(f"{Colors.colorize('Enter array size:', Colors.YELLOW)} "))
            return [random.randint(1, 100) for _ in range(size)]
        except ValueError:
            print(Colors.colorize("Invalid input. Using default array.", Colors.RED))
            return [random.randint(1, 100) for _ in range(10)]
    elif choice == "3":
        try:
            arr_str = input(f"{Colors.colorize('Enter numbers (comma-separated):', Colors.YELLOW)} ")
            return [int(x.strip()) for x in arr_str.split(",")]
        except ValueError:
            print(Colors.colorize("Invalid input. Using default array.", Colors.RED))
            return [random.randint(1, 100) for _ in range(10)]
    else:
        return [random.randint(1, 100) for _ in range(10)]


def run_sorting_demo():
    """Run sorting algorithm demo."""
    while True:
        sorting_menu()
        choice = input(f"{Colors.colorize('Choose algorithm (1-4):', Colors.YELLOW)} ").strip()
        
        if choice == "4":
            break
        
        if choice not in ["1", "2", "3"]:
            print(Colors.colorize("Invalid choice. Try again.", Colors.RED))
            continue
        
        array = get_array_input()
        delay = 0.05  # Faster for visibility
        
        visualizer = SortingVisualizer(array, delay)
        
        try:
            if choice == "1":
                result, stats = visualizer.bubble_sort(visualize=True)
            elif choice == "2":
                result, stats = visualizer.selection_sort(visualize=True)
            else:  # choice == "3"
                result, stats = visualizer.insertion_sort(visualize=True)
            
            print_stats(stats)
            input(f"\n{Colors.colorize('Press Enter to continue...', Colors.CYAN)}")
            
        except KeyboardInterrupt:
            print(f"\n{Colors.colorize('Interrupted by user.', Colors.RED)}")
            break


def run_graph_demo():
    """Run graph traversal demo."""
    print_header("GRAPH TRAVERSAL DEMO")
    
    # Create a sample graph
    visualizer = GraphVisualizer(delay=0.2)
    
    edges = [
        (0, 1), (0, 2), (1, 3), (1, 4),
        (2, 5), (3, 6), (5, 6), (4, 5)
    ]
    
    visualizer.add_edges(edges)
    
    print(f"{Colors.colorize('Sample Graph:', Colors.CYAN)}")
    visualizer.display_graph()
    
    print(f"\n{Colors.colorize('Running BFS from node 0:', Colors.CYAN)}")
    input(f"{Colors.colorize('Press Enter to start...', Colors.CYAN)}")
    bfs_order, bfs_stats = visualizer.bfs(0, visualize=True)
    
    print(f"\n{Colors.colorize('Running DFS from node 0:', Colors.CYAN)}")
    input(f"{Colors.colorize('Press Enter to start...', Colors.CYAN)}")
    dfs_order, dfs_stats = visualizer.dfs(0, visualize=True)
    
    print(f"\n{Colors.colorize('Traversal Comparison:', Colors.CYAN)}")
    print(f"  BFS Order: {' → '.join(str(x) for x in bfs_order)}")
    print(f"  DFS Order: {' → '.join(str(x) for x in dfs_order)}")
    print()
    
    input(f"{Colors.colorize('Press Enter to continue...', Colors.CYAN)}")


def run_comparison():
    """Compare sorting algorithms on the same data."""
    print_header("SORTING ALGORITHM COMPARISON")
    
    array = get_array_input()
    print(f"\n{Colors.colorize('Comparing algorithms (no visualization)...', Colors.CYAN)}\n")
    
    algorithms = [
        ("Bubble Sort", lambda arr: SortingVisualizer(arr, 0).bubble_sort(visualize=False)),
        ("Selection Sort", lambda arr: SortingVisualizer(arr, 0).selection_sort(visualize=False)),
        ("Insertion Sort", lambda arr: SortingVisualizer(arr, 0).insertion_sort(visualize=False)),
    ]
    
    results = []
    for name, algo_func in algorithms:
        _, stats = algo_func(array)
        results.append((name, stats))
    
    # Print comparison table
    print(f"{Colors.colorize('Algorithm Comparison Results:', Colors.BOLD)}")
    print("-" * 70)
    print(f"{'Algorithm':<20} {'Comparisons':<15} {'Swaps':<15} {'Steps':<15}")
    print("-" * 70)
    
    for name, stats in results:
        print(f"{name:<20} {stats['comparisons']:<15} {stats['swaps']:<15} {stats['steps']:<15}")
    
    print("-" * 70)
    print()
    
    # Find best algorithm
    min_comparisons = min(r[1]['comparisons'] for r in results)
    best = [r[0] for r in results if r[1]['comparisons'] == min_comparisons][0]
    
    print(Colors.colorize(f"✓ Best for this data: {best} ({min_comparisons} comparisons)", Colors.GREEN))
    print()
    
    input(f"{Colors.colorize('Press Enter to continue...', Colors.CYAN)}")


def print_stats(stats: dict):
    """Print algorithm statistics."""
    print(f"\n{Colors.colorize('Statistics:', Colors.BOLD)}")
    print(f"  Comparisons: {Colors.colorize(str(stats['comparisons']), Colors.YELLOW)}")
    print(f"  Swaps: {Colors.colorize(str(stats['swaps']), Colors.YELLOW)}")
    print(f"  Total Steps: {Colors.colorize(str(stats['steps']), Colors.YELLOW)}")
    print(f"  Sorted: {Colors.colorize('✓', Colors.GREEN) if stats.get('is_sorted') else Colors.colorize('✗', Colors.RED)}")


def main():
    """Main entry point."""
    while True:
        try:
            print_menu()
            choice = input(f"{Colors.colorize('Choose option (1-4):', Colors.YELLOW)} ").strip()
            
            if choice == "1":
                run_sorting_demo()
            elif choice == "2":
                run_graph_demo()
            elif choice == "3":
                run_comparison()
            elif choice == "4":
                print(Colors.colorize("\nThanks for using Algorithm Visualizer! 👋", Colors.GREEN))
                break
            else:
                print(Colors.colorize("Invalid choice. Try again.", Colors.RED))
                input(f"{Colors.colorize('Press Enter to continue...', Colors.CYAN)}")
        
        except KeyboardInterrupt:
            print(f"\n{Colors.colorize('\nInterrupted by user.', Colors.RED)}")
            break
        except Exception as e:
            print(Colors.colorize(f"Error: {str(e)}", Colors.RED))
            input(f"{Colors.colorize('Press Enter to continue...', Colors.CYAN)}")


if __name__ == "__main__":
    main()
