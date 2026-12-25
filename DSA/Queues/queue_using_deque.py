'''
Queue implementation using two stacks. Stacks are implemented using deque.

This implementation supports enqueue, dequeue, peek, and checking if the queue is empty.

Example:
    q = QueueUsingDeque()
    q.enqueue(1)
    q.enqueue(2)
    print(q.dequeue())  # Output: 1
'''

class QueueUsingDeque():
    def __init__(self):
        from collections import deque
        self.deque = deque()

    def is_empty(self):
        return not self.deque

    def enqueue(self, item):
        self.deque.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.deque.popleft()

    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.deque[0]

# Example usage
if __name__ == "__main__":
    print("Queue Using Deque Implementation")
    q = QueueUsingDeque()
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