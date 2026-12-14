'''
Reverse a Singly Linked List.

Example:
Input: 1 - 2 - 3 - 4
Output: 4 - 3 - 2 - 1

Time Complexity: O(n), where n is the number of nodes in the linked list.
Space Complexity: O(1)
'''

class LinkedList:
    def __init__(self, value):
        self.value = value
        self.next = None

    def reverse(self):
        prev = None
        current = self
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        return prev