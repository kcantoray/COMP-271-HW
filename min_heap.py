
"""Array-based MinHeap implementation for COMP 271."""


def parent(i: int) -> int:
    """Return the index of the parent of the element at index i."""
    return (i - 1) // 2


def left_child(i: int) -> int:
    """Return the index of the left child of the element at index i."""
    return 2 * i + 1


def right_child(i: int) -> int:
    """Return the index of the right child of the element at index i."""
    return 2 * i + 2


class MinHeap:
    """An array-based min-heap."""

    def __init__(self):
        """Create an empty min-heap."""
        self._underlying = []

    def __len__(self) -> int:
        """Return the number of elements in the heap."""
        return len(self._underlying)

    def find(self) -> int | None:
        """Return the minimum element, or None if the heap is empty."""
        result = None

        if self._underlying:
            result = self._underlying[0]

        return result

    def add(self, value: int) -> None:
        """Add a value to the min-heap."""
        self._underlying.append(value)
        i = len(self._underlying) - 1

        # Sift up while the child is smaller than its parent.
        while i > 0 and self._underlying[i] < self._underlying[parent(i)]:
            p = parent(i)
            self._underlying[i], self._underlying[p] = (
                self._underlying[p],
                self._underlying[i],
            )
            i = p

    def remove(self) -> int | None:
        """Remove and return the minimum, or None if the heap is empty."""
        result = None

        if self._underlying:
            result = self._underlying[0]
            last = self._underlying.pop()

            if self._underlying:
                self._underlying[0] = last
                self.restore(0)

        return result

    def restore(self, parent_index: int) -> None:
        """Restore the min-heap property starting at parent_index."""
        n = len(self._underlying)
        keep_going = True

        while left_child(parent_index) < n and keep_going:
            smallest = left_child(parent_index)
            right = right_child(parent_index)

            if right < n and self._underlying[right] < self._underlying[smallest]:
                smallest = right

            if self._underlying[parent_index] <= self._underlying[smallest]:
                keep_going = False
            else:
                self._underlying[parent_index], self._underlying[smallest] = (
                    self._underlying[smallest],
                    self._underlying[parent_index],
                )
                parent_index = smallest


if __name__ == "__main__":
    heap = MinHeap()
    values = [3, 1, 7, 5, 9, -2]

    for value in values:
        heap.add(value)

    removed = []
    while len(heap) > 0:
        removed.append(heap.remove())

    assert removed == [-2, 1, 3, 5, 7, 9]

