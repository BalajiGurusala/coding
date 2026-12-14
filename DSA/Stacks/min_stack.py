'''
Implement a stack that supports push, pop, top, and retrieving the minimum element in constant time.

Example:
Input:
push(1)
push(2)
push(-1)
get_min() -> -1
pop()
get_min() -> 1

Time Complexity: O(1) for all operations.
Space Complexity: O(n), where n is the number of elements in the stack.
'''

class min_stack:
    def __init__(self):
        self.stack = []
        self.min_stack = []
        self.size = 0

    def push(self, value):
        self.stack.append(value)

        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)
        self.size += 1

    def pop(self):
        value = self.stack.pop()
        if value == self.min_stack[-1]:
            self.min_stack.pop()
        self.size -= 1
        return value 

    def top(self):
        return self.stack[-1]

    def get_min(self):
        return self.min_stack[-1]

if __name__ == "__main__":
    stack = min_stack()
    stack.push(1)
    stack.push(2)
    stack.push(-1)
    stack.push(3)
    print(stack.top())  # -> 3
    print(stack.get_min())  # -> -1
    stack.pop()
    print(stack.get_min())  # -> 1