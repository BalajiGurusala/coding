'''
Detect if a linked list has a cycle.

Example:

Input: head = [3,2,0,-4], pos = 1
Output: true

Time Complexity: O(n)
Space Complexity: O(1)
'''

import __main__


class LinkedList:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    def has_cycle(self):
        slow = self
        fast = self
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

if __name__ == "__main__":
    # Example usage:
    head = LinkedList(3)
    node2 = LinkedList(2)
    node3 = LinkedList(0)
    node4 = LinkedList(-4)
    head.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node2  # Creates a cycle
    print(head.has_cycle())  # Output: True