'''
Queue implementation using two stacks.

This implementation supports enqueue, dequeue, and checking if the queue is empty.

Example:
    q = QueueUsingStacks()
    q.enqueue(1)
    q.enqueue(2)
    print(q.dequeue())  # Output: 1
'''

class QueueUsingStacks:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def is_empty(self):
        return not self.stack1 and not self.stack2

    def enqueue(self, item):
        self.stack1.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop()

    def peek(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2[-1]

# Example usage
print("Queue Using Stacks Implementation")
q = QueueUsingStacks()
q.enqueue(1)
q.enqueue(2)
print(q.dequeue())  # Output: 1
print(q.dequeue())  # Output: 2
# Trying to dequeue from empty queue will raise an error
try:
    print(q.dequeue())
except IndexError as e:
    print(e)  # Output: Queue is empty
# Trying to peek from empty queue will raise an error
try:
    print(q.peek())
except IndexError as e:
    print(e)  # Output: Queue is empty

from collections import deque

class QueueUsingStacksV2:
    def __init__(self):
        self.stack1 = deque()
        self.stack2 = deque()

    def is_empty(self):
        return not self.stack1 and not self.stack2

    def enqueue(self, item):
        self.stack1.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop()

    def peek(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2[-1]

# Example usage for QueueUsingStacksV2
if __name__ == "__main__":
    print("Queue Using Stacks V2 Implementation")
    q = QueueUsingStacksV2()
    q.enqueue(1)
    q.enqueue(2)
    print(q.dequeue())  # Output: 1
    print(q.dequeue())  # Output: 2
    # Trying to dequeue from empty queue will raise an error
    try:
        print(q.dequeue())
    except IndexError as e:
        print(e)  # Output: Queue is empty
    # Trying to peek from empty queue will raise an error
    try:
        print(q.peek())
    except IndexError as e:
        print(e)  # Output: Queue is empty