

"""
Assignment 9 – Sorting with a Min-Heap

Use your MinHeap implementation to sort a list.
Do not use list.sort(), sorted(), or Python's heapq module.
"""

from min_heap import MinHeap


def sort_heap(values: list[int]) -> list[int]:
    """
    Return a new list containing the values in ascending order.

    Do not modify the original list.
    """
    heap = MinHeap()

    # Add every value to the min-heap.
    for value in values:
        heap.add(value)

    sorted_values = []

    # Remove the smallest value until the heap is empty.
    while len(heap) > 0:
        smallest = heap.remove()

        if smallest is not None:
            sorted_values.append(smallest)

    return sorted_values


"""
Complexity Analysis

1. What is the total time required to insert n elements into the min-heap?
Explain your answer:

O(n log n)

Each insertion takes O(log n) time because the heap may need to
move an element up to maintain the heap property. Since we insert
n elements, the total time is O(n log n).


2. What is the total time required to remove n elements from the min-heap?
Explain your answer:

O(n log n)

Each removal takes O(log n) time because the heap may need to
move an element down to maintain the heap property. Since we
remove n elements, the total time is O(n log n).


3. What is the total time complexity of sort_heap?
Explain your answer:

O(n log n)

The function inserts n elements and removes n elements.
Both operations take O(n log n) time, so the overall
time complexity is O(n log n).


4. What is the additional space complexity of sort_heap?
Explain your answer:

O(n)

The min-heap stores n elements, and the sorted_values list
also stores n elements. Therefore, the additional space
complexity is O(n).
"""


if __name__ == "__main__":
    # Test a regular unsorted list.
    values = [8, 3, 5, 1, 9, -2, 4]

    result = sort_heap(values)

    print("Original list:", values)
    print("Sorted list:", result)

    assert result == [-2, 1, 3, 4, 5, 8, 9]
    assert values == [8, 3, 5, 1, 9, -2, 4]

    # Test an empty list.
    assert sort_heap([]) == []

    # Test a list with one element.
    assert sort_heap([7]) == [7]
    
    # Test negative numbers and duplicates.
    assert sort_heap([-5, 3, -5, 0, 2]) == [-5, -5, 0, 2, 3]


