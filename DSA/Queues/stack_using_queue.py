'''
Stack implementation using a single queue. The queue is implemented using a deque   .

This implementation supports push, pop, top, and checking if the stack is empty.

Example:
    s = StackUsingQueue()
    s.push(1)
    s.push(2)
    print(s.pop())  # Output: 2
    print(s.pop())  # Output: 1
    # Trying to pop from empty stack will raise an error
    try:
        print(s.pop())
    except IndexError as e:
        print(e)  # Output: Stack is empty
    # Trying to top from empty stack will raise an error
    try:
        print(s.top())
    except IndexError as e:
        print(e)  # Output: Stack is empty
'''

class StackUsingQueue:
    def __init__(self):
        from collections import deque
        self.queue = deque()

    def is_empty(self):
        return not self.queue

    def push(self, item):
        self.queue.append(item)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.queue.popleft()

    def top(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.queue[0]