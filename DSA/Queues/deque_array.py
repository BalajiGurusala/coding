'''
Deque implementation using a fixed-size list.

This implementation supports adding and removing elements from both ends.

Example:
    dq = Deque(5)
    dq.add_front(1)
    dq.add_rear(2)
    print(dq.remove_front())  # Output: 1
'''

class Deque:
    def __init__(self, size):
        self.size = size
        self.deque = [None] * size
        self.head = self.tail = -1

    def is_empty(self):
        return self.head == -1

    def is_full(self):
        return (self.tail + 1) % self.size == self.head

    def add_front(self, item):
        if self.is_full():
            raise OverflowError("Deque is full")
        if self.is_empty():
            self.head = self.tail = 0
        else:
            self.head = (self.head - 1 + self.size) % self.size
        self.deque[self.head] = item

    def add_rear(self, item):
        if self.is_full():
            raise OverflowError("Deque is full")
        if self.is_empty():
            self.head = self.tail = 0
        else:
            self.tail = (self.tail + 1) % self.size
        self.deque[self.tail] = item

    def remove_front(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        item = self.deque[self.head]
        if self.head == self.tail:
            self.head = self.tail = -1
        else:
            self.head = (self.head + 1) % self.size
        return item

    def remove_rear(self):
        if self.is_empty():
            raise IndexError("Deque is empty")
        item = self.deque[self.tail]
        if self.head == self.tail:
            self.head = self.tail = -1
        else:
            self.tail = (self.tail - 1 + self.size) % self.size
        return item


print("Deque Implementation")
dq = Deque(5)
dq.add_front(1)
dq.add_rear(2)
print(dq.remove_front())  # Output: 1
print(dq.remove_rear())   # Output: 2
# Trying to remove from empty deque will raise an error
try:
    print(dq.remove_front())
except IndexError as e:
    print(e)  # Output: Deque is empty
try:
    print(dq.remove_rear())
except IndexError as e:
    print(e)  # Output: Deque is empty