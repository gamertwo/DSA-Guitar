"""
DataStructure.py

A fixed-size circular queue (ring buffer) that stores the sound samples
for the Karplus-Strong guitar-string simulation.

Why a circular queue:
- Adding at the rear and removing from the front are both O(1).
- The size is fixed, so the buffer never grows or shrinks.
- No items are shifted; only the front and rear indexes move.
"""


class RingBuffer:
    """A first-in, first-out (FIFO) queue built on a fixed-size circular array."""

    def __init__(self, capacity):
        """Create an empty buffer that can hold `capacity` items."""
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive whole number")

        self.capacity = capacity          # maximum number of items
        self.data = [0.0] * capacity      # the fixed array of slots
        self.front = 0                    # index of the oldest item
        self.rear = 0                     # index where the next item goes
        self.count = 0                    # how many items are stored now

    def size(self):
        """Return how many items are stored."""
        return self.count

    def is_empty(self):
        """Return True if there are no items."""
        return self.count == 0

    def is_full(self):
        """Return True if every slot is used."""
        return self.count == self.capacity

    def enqueue(self, x):
        """Add x at the rear. Raises OverflowError if the buffer is full."""
        if self.is_full():
            raise OverflowError("Cannot enqueue: buffer is full")

        self.data[self.rear] = x
        self.rear = (self.rear + 1) % self.capacity   # wrap back to 0 at the end
        self.count += 1

    def dequeue(self):
        """Remove and return the item at the front. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Cannot dequeue: buffer is empty")

        value = self.data[self.front]
        self.front = (self.front + 1) % self.capacity  # wrap back to 0 at the end
        self.count -= 1
        return value

    def peek(self):
        """Return the item at the front without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Cannot peek: buffer is empty")

        return self.data[self.front]

    def clear(self):
        """Empty the buffer. The capacity stays the same."""
        self.front = 0
        self.rear = 0
        self.count = 0

    def to_list(self):
        """Return the stored items in order, front to rear (for tests and printing)."""
        items = []
        index = self.front
        for _ in range(self.count):
            items.append(self.data[index])
            index = (index + 1) % self.capacity
        return items

    def __len__(self):
        """Lets you write len(buffer)."""
        return self.count

    def __str__(self):
        """Lets you print(buffer) and see its items."""
        return f"RingBuffer({self.to_list()})"

