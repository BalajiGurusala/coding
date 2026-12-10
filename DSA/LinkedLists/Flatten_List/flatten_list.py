'''
Flatten a multilevel linked list into a single-level linked list.

Example:
Input: 1 - 2 - 3
            |
            4 - 5 - 6 - 7
                    |
                    8 - 9

Output: 1 - 2 - 3 - 4 - 5 - 6 - 7 - 8 - 9

Time Complexity: O(n), where n is the total number of nodes in the multilevel linked list.
Space Complexity: O(1)
'''

class LinkedList:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.child = None

    # Flattens the multilevel linked list into a single-level linked list.
    # Returns the head of the flattened list. DFS approach.
    def flatten_dfs(self):
        current = self
        while current:
            if current.child:
                next_node = current.next
                current.next = current.child
                current.child = None
                tail = current.next
                while tail.next:
                    tail = tail.next
                tail.next = next_node
            current = current.next
        return self

    def flatten_bfs(self):
            current = self
            while current:
                if current.child:
                    next_node = current.child
                    current.child = None
                    tail = current
                    while tail.next:
                        tail = tail.next
                    tail.next = next_node
                current = current.next
            return self 

if __name__ == "__main__": 
    head = LinkedList(1)
    head.next = LinkedList(2)
    head.next.next = LinkedList(3)

    head.next.child = LinkedList(4)
    head.next.child.next = LinkedList(5)
    head.next.child.next.next = LinkedList(6)
    head.next.child.next.next.next = LinkedList(7)

    head.next.child.next.next.child = LinkedList(8)
    head.next.child.next.next.child.next = LinkedList(9)

    flattened_head = head.flatten_dfs()
    current = flattened_head
    while current:
        print(current.value, end=" - " if current.next else "\n")
        current = current.next  

    head = LinkedList(1)
    head.next = LinkedList(2)
    head.next.next = LinkedList(3)

    head.next.child = LinkedList(4)
    head.next.child.next = LinkedList(5)
    head.next.child.next.next = LinkedList(6)
    head.next.child.next.next.next = LinkedList(7)

    head.next.child.next.next.child = LinkedList(8)
    head.next.child.next.next.child.next = LinkedList(9)
    
    flattened_head_bfs = head.flatten_bfs()
    current = flattened_head_bfs
    while current:
        print(current.value, end=" - " if current.next else "\n")
        current = current.next