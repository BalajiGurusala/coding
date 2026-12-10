'''
Dutch National Flag problem: Sort a Linked List containing <x, =x, and >x elements. 

Example:

Input: head = [2, 0, 2, 1, 1, 0], x = 1
Output: [0, 0, 1, 1, 2, 2]

Time Complexity: O(n)
Space Complexity: O(1)
'''

class LinkedList:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def dutch_flag_sort(self, x):
        less_head = less_tail = LinkedList(0)
        equal_head = equal_tail = LinkedList(0)
        greater_head = greater_tail = LinkedList(0)

        current = self
        while current:
            if current.val < x:
                less_tail.next = current
                less_tail = less_tail.next
            elif current.val == x:
                equal_tail.next = current
                equal_tail = equal_tail.next
            else:
                greater_tail.next = current
                greater_tail = greater_tail.next
            current = current.next

        greater_tail.next = None
        equal_tail.next = greater_head.next
        less_tail.next = equal_head.next

        return less_head.next

if __name__ == "__main__":
    # Example usage:
    head = LinkedList(2)
    node2 = LinkedList(0)
    node3 = LinkedList(2)
    node4 = LinkedList(1)
    node5 = LinkedList(1)
    node6 = LinkedList(0)
    head.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = node5
    node5.next = node6
    x = 1
    sorted_head = head.dutch_flag_sort(x)
    current = sorted_head
    result = []
    while current:
        result.append(current.val)
        current = current.next
    print(result)  # Output: [0, 0, 1, 1, 2, 2]