
"""COMP 271 - Assignment 8: Open Addressing and Probing."""

from __future__ import annotations

import random
import string
import matplotlib.pyplot as plt


# Experiment constants
TABLE_CAPACITY = 101
NUMBER_OF_TRIALS = 20
MAX_CONSECUTIVE_FAILURES = 50
STRING_LENGTH = 8

# Graph constants
MIN_LOAD_FACTOR = 0.0
MAX_LOAD_FACTOR = 1.0


class ProbingHashTable:
    """Store strings using linear or quadratic probing."""

    _DEFAULT_CAPACITY: int = 11
    _PROBE_MODES: tuple[str, str] = ("linear", "quadratic")
    _DEFAULT_PROBING_MODE: str = _PROBE_MODES[0]
    _TOMBSTONE: object = object()

    def __init__(
        self,
        capacity: int = _DEFAULT_CAPACITY,
        mode: str = _DEFAULT_PROBING_MODE,
    ) -> None:
        """Create an empty table with the given capacity and probing mode."""
        if mode not in self._PROBE_MODES:
            mode = self._DEFAULT_PROBING_MODE

        self._capacity = capacity
        self._mode = mode
        self._table: list[str | None | object] = [None] * capacity
        self._size = 0

    def _hash(self, key: int) -> int:
        """Convert an integer key to a table index."""
        return key % self._capacity

    def _probe(self, position: int, attempt: int) -> int:
        """Return the index for the given probing attempt."""
        if self._mode == "linear":
            prob = (position + attempt) % self._capacity
        else:
            prob = (position + attempt * attempt) % self._capacity

        return prob

    def _probe_limit(self) -> int:
        """Return the number of distinct positions in the probe sequence."""
        limit = self._capacity

        if self._mode == "quadratic":
            limit = (self._capacity + 1) // 2

        return limit
        
    def load_factor(self) -> float:
        """Return the proportion of active entries in the table."""
        return self._size / self._capacity

    def size(self) -> int:
        """Return the number of active entries."""
        return self._size

    def insert(self, value: str) -> tuple[bool, list[int]]:
        """Insert a new value; return (inserted, indices probed)."""
        probes: list[int] = []
        inserted = False
        duplicate = False
        first_tombstone = None

        index = self._hash(abs(hash(value)))
        attempt = 0
        finished = False

        while attempt < self._probe_limit() and not finished:
            probe_index = self._probe(index, attempt)
            probes.append(probe_index)
            slot = self._table[probe_index]

            if slot == value:
                duplicate = True
                finished = True

            elif slot is self._TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = probe_index

            elif slot is None:
                if first_tombstone is None:
                    first_tombstone = probe_index

                finished = True

            attempt += 1

        if first_tombstone is not None and not duplicate:
            self._table[first_tombstone] = value
            self._size += 1
            inserted = True

        return inserted, probes

    def contains(self, value: str) -> bool:
        """Return True if value is present, otherwise False."""
        found = False
        index = self._hash(abs(hash(value)))
        attempt = 0
        finished = False

        while attempt < self._probe_limit() and not finished:
            probe_index = self._probe(index, attempt)
            slot = self._table[probe_index]

            if slot is None:
                finished = True

            elif slot is self._TOMBSTONE:
                pass

            elif slot == value:
                found = True
                finished = True

            attempt += 1

        return found

    def remove(self, value: str) -> bool:
        """Remove value if found; return whether removal succeeded."""
        removed = False
        index = self._hash(abs(hash(value)))
        attempt = 0
        finished = False

        while attempt < self._probe_limit() and not finished:
            probe_index = self._probe(index, attempt)
            slot = self._table[probe_index]

            if slot is None:
                finished = True

            elif slot == value:
                self._table[probe_index] = self._TOMBSTONE
                self._size -= 1
                removed = True
                finished = True

            attempt += 1

        return removed


def random_string(length: int) -> str:
    """Return a random string of letters of the requested length."""
    letters = string.ascii_letters
    result = ""

    for _ in range(length):
        result += random.choice(letters)

    return result


def run_experiment() -> None:
    """Compare insertion probes for linear and quadratic probing."""

    modes = ("linear", "quadratic")

    linear_load_factors: list[float] = []
    linear_averages: list[float] = []

    quadratic_load_factors: list[float] = []
    quadratic_averages: list[float] = []

    for mode in modes:

        # Store probe totals and successful insertion counts.
        probe_totals = [0] * TABLE_CAPACITY
        successful_counts = [0] * TABLE_CAPACITY

        failed_attempts = 0
        failed_load_factors: list[float] = []

        for trial in range(NUMBER_OF_TRIALS):

            # Start each trial with a fresh hash table.
            table = ProbingHashTable(TABLE_CAPACITY, mode)

            consecutive_failures = 0

            while (
                table.size() < TABLE_CAPACITY
                and consecutive_failures < MAX_CONSECUTIVE_FAILURES
            ):

                value = random_string(STRING_LENGTH)

                # Generate another value if this one is already present.
                while table.contains(value):
                    value = random_string(STRING_LENGTH)

                inserted, probes = table.insert(value)

                if inserted:
                    # Record probes according to the new table size.
                    position = table.size() - 1

                    probe_totals[position] += len(probes)
                    successful_counts[position] += 1

                    consecutive_failures = 0

                else:
                    # Record unsuccessful insertion attempts separately.
                    failed_attempts += 1
                    failed_load_factors.append(table.load_factor())
                    consecutive_failures += 1

        # Calculate average probes for each load factor.
        load_factors: list[float] = []
        average_probes: list[float] = []

        for position in range(TABLE_CAPACITY):

            if successful_counts[position] > 0:

                load_factor = (
                    position + 1
                ) / TABLE_CAPACITY

                average = (
                    probe_totals[position] / successful_counts[position]
                )

                load_factors.append(load_factor)
                average_probes.append(average)

        # Save the results for the correct probing method.
        if mode == "linear":
            linear_load_factors = load_factors
            linear_averages = average_probes

        else:
            quadratic_load_factors = load_factors
            quadratic_averages = average_probes

        print("\nProbing method:", mode)
        print("Total failed attempts:", failed_attempts)
        print("Load factors at failed attempts:", failed_load_factors)

        if load_factors:
            print("Highest load factor:", max(load_factors))

    # Generate the comparison graph.
    plt.figure()

    plt.plot(
        linear_load_factors,
        linear_averages,
        label="Linear Probing"
    )

    plt.plot(
        quadratic_load_factors,
        quadratic_averages,
        label="Quadratic Probing"
    )

    plt.xlabel("Load Factor")
    plt.ylabel("Average Probes per Successful Insertion")
    plt.title("Linear vs Quadratic Probing")

    plt.xlim(MIN_LOAD_FACTOR, MAX_LOAD_FACTOR)

    plt.legend()
    plt.grid(True)

    plt.savefig("assignment8.png")
    plt.show()

def find_collision_values(capacity: int) -> tuple[str, str, str]:
    """Generate three different strings with the same initial hash index."""
    first_value = random_string(STRING_LENGTH)
    first_index = abs(hash(first_value)) % capacity

    second_value = random_string(STRING_LENGTH)

    while (
        second_value == first_value
        or abs(hash(second_value)) % capacity != first_index
    ):
        second_value = random_string(STRING_LENGTH)

    third_value = random_string(STRING_LENGTH)

    while (
        third_value == first_value
        or third_value == second_value
        or abs(hash(third_value)) % capacity != first_index
    ):
        third_value = random_string(STRING_LENGTH)

    return first_value, second_value, third_value


def test_collision_handling(mode: str) -> None:
    """Test collisions, deletion, and tombstone reuse."""
    print("\nTesting collisions with", mode, "probing")

    table = ProbingHashTable(11, mode)

    first, second, third = find_collision_values(11)

    table.insert(first)
    table.insert(second)

    print("Initial size:", table.size())
    print("Contains second value:", table.contains(second))

    print("Remove first value:", table.remove(first))
    print("Contains second after removal:", table.contains(second))

    duplicate, probes = table.insert(second)

    print("Duplicate after tombstone:", duplicate)

    inserted, probes = table.insert(third)

    print("Insert third colliding value:", inserted)
    print("Final size:", table.size())


def main() -> None:
    """Run basic checks and the probing experiment."""
    
    # Test both probing methods.
    for mode in ("linear", "quadratic"):

        print("\nTesting", mode, "probing")

        table = ProbingHashTable(11, mode)

        table.insert("apple")
        table.insert("banana")
        table.insert("cherry")

        print("Initial size:", table.size())

        # Test duplicate insertion.
        duplicate, duplicate_probes = table.insert("apple")

        print("Duplicate insertion:", duplicate)
        print("Size after duplicate:", table.size())

        # Test searching and deletion.
        print("Contains apple:", table.contains("apple"))

        print("Remove banana:", table.remove("banana"))
        print("Contains banana:", table.contains("banana"))
        print("Contains cherry:", table.contains("cherry"))

        print("Size after removal:", table.size())

        # Test reinsertion.
        inserted, probes = table.insert("banana")

        print("Reinsert banana:", inserted)
        print("Probes:", probes)
        print("Final size:", table.size())

        # Test collisions and tombstone reuse.
        test_collision_handling(mode)

    # Run the performance experiment.
    run_experiment()


if __name__ == "__main__":
    main()
