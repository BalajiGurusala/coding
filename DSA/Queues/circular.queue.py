'''
Circular Queue implementation using a fixed-size list.

This implementation supports enqueue, dequeue, and checking if the queue is empty or full.

Example:
    cq = CircularQueue(5)
    cq.enqueue(1)
    cq.enqueue(2)
    print(cq.dequeue())  # Output: 1
'''

class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.head = self.tail = -1

    def is_empty(self):
        return self.head == -1

    def is_full(self):
        return (self.tail + 1) % self.size == self.head

    def enqueue(self, item):
        if self.is_full():
            self.resize()
        if self.is_empty():
            self.head = 0
        self.tail = (self.tail + 1) % self.size
        self.queue[self.tail] = item

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        item = self.queue[self.head]
        if self.head == self.tail:
            self.head = self.tail = -1
        else:
            self.head = (self.head + 1) % self.size
        return item

    def resize(self):
        new_queue = [None] * (2 * self.size)
        i = 0
        if not self.is_empty():
            j = self.head
            while True:
                new_queue[i] = self.queue[j]
                if j == self.tail:
                    break
                j = (j + 1) % self.size
                i += 1
        self.head = 0
        self.tail = i
        self.size *= 2
        self.queue = new_queue


print("Circular Queue Implementation")
cq = CircularQueue(5)
cq.enqueue(1)
cq.enqueue(2)
print(cq.dequeue())  # Output: 1
print(cq.dequeue())  # Output: 2
# Trying to dequeue from empty queue will raise an error
try:
    print(cq.dequeue())
except IndexError as e:
    print(e)  # Output: Queue is empty