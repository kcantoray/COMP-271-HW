
"""Heap sort implementation for COMP 271."""

from min_heap import MinHeap


def sort_heap(values: list[int]) -> list[int]:
    """Return a new list containing the values in ascending order."""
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


if __name__ == "__main__":
    values = [8, 3, 5, 1, 9, -2, 4]

    result = sort_heap(values)

    print("Original list:", values)
    print("Sorted list:", result)

    assert result == [-2, 1, 3, 4, 5, 8, 9]
    assert values == [8, 3, 5, 1, 9, -2, 4]

    # Test an empty list.
    assert sort_heap([]) == []

    # Test negative numbers and duplicates.
    assert sort_heap([-5, 3, -5, 0, 2]) == [-5, -5, 0, 2, 3]

