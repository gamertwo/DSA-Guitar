


class RingBuffer:
    def __init__(self,capacity):
        if capacity <= 0:
            ReferenceError
        else:
            self.data = [0.0] * capacity
            self.front = 0
            self.rear = 0
            self.count = 0

    def size(self):
        return self.count

    def is_full(self):
        if self.count == self.capacity:
            return True
        else:
            return False

    def is_empty(self):
        return self.count == self.capacity

    def enqueue(self,x):
        if self.isfull():
            raise OverflowError("Cannot do this")


        self.data[self.rear] = x

        self.rear = (self.rear + 1) % self.capacity

        self.count += 1

