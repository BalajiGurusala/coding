'''
Queue implementation using one stack. The stack is implemented using a list.

This implementation supports enqueue, dequeue, peek, and checking if the queue is empty.

Example:
    q = QueueUsingOneStack()
    q.enqueue(1)
    q.enqueue(2)
    print(q.dequeue())  # Output: 1
'''

'''
This implementation uses a single stack to simulate the behavior of a queue. 
The enqueue operation is straightforward, while the dequeue and peek operations are 
implemented recursively to access the bottom element of the stack.
'''
class QueueUsingOneStack:
    def __init__(self):
        self.stack = []

    def is_empty(self):
        return not self.stack

    def enqueue(self, item):
        self.stack.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        
        if len(self.stack) == 1:
            return self.stack.pop()
        
        item = self.stack.pop()
        result = self.dequeue()
        self.stack.append(item)
        return result

    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        if len(self.stack) == 1:
            return self.stack[-1]
        item = self.stack.pop()
        result = self.peek()
        self.stack.append(item)
        return result

# Example usage
if __name__ == "__main__":
    print("Queue Using One Stack Implementation")
    q = QueueUsingOneStack()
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

class QueueUsingStackV2:
    def __init__(self):
        self.stack = []

    def is_empty(self):
        return not self.stack

    def enqueue(self, item):
        if self.is_empty():
            self.stack.append(item)
            return
        else:
            temp = self.stack.pop()
            self.enqueue(item)
            self.stack.append(temp) 

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.stack.pop()
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        if len(self.stack) == 1:
            return self.stack[-1]
        item = self.stack.pop()
        result = self.peek()
        self.stack.append(item)
        return result

print("Queue Using Stack V2 Implementation")
print("Example usage")
s = QueueUsingStackV2()
s.enqueue(1)
s.enqueue(2)
print(s.dequeue())  # Output: 1
print(s.dequeue())  # Output: 2
try:
    print(s.dequeue())
except IndexError as e:
    print(e)  # Output: Queue is empty
try:
    print(s.peek())
except IndexError as e:
    print(e)  # Output: Queue is empty  