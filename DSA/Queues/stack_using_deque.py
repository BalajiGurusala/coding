'''
Stack implementation using a deque.

This implementation supports push, pop, and checking if the stack is empty.

Example:
    s = StackUsingDeque()
    s.push(1)
    s.push(2)
    print(s.pop())  # Output: 2
'''

from collections import deque

class StackUsingDeque:
    def __init__(self):
        self.deque = deque()

    def is_empty(self):
        return not self.deque

    def push(self, item):
        self.deque.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.deque.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.deque[-1]

# Example usage
if __name__ == "__main__":
    print("Stack Using Deque Implementation")
    s = StackUsingDeque()
    s.push(1)
    s.push(2)
    print(s.pop())  # Output: 2
    print(s.pop())  # Output: 1
    # Trying to pop from empty stack will raise an error
    try:
        print(s.pop())
    except IndexError as e:
        print(e)  # Output: Stack is empty
    # Trying to peek from empty stack will raise an error
    try:
        print(s.peek())
    except IndexError as e:
        print(e)  # Output: Stack is empty  