'''
Next Greater Element Problem

The next greater element problem is to find the next greater element for each element in an array.
The next greater element for an element x is the first greater element on the right side of x in the array.
If no such element exists, the next greater element is -1.

Example:
Input: [4, 5, 2, 25]
Output: [5, 25, 25, -1]

Time Complexity: O(n)
Space Complexity: O(n)
'''

from inspect import stack
from turtle import st

'''
Forward pass (left → right):
You keep indices whose next greater is not found yet.
When current value is bigger, it resolves (pops) those previous smaller indices.
'''
def next_greater_element_forward(arr):
    n = len(arr)
    result = [-1] * n
    stack = []
    
    for i in range(n):
        while stack and arr[stack[-1]] < arr[i]:
            result[stack.pop()] = arr[i]
        stack.append(i)
    
    return result

# Example usage
arr = [4, 5, 2, 25]
print(next_greater_element_forward(arr))

'''
Reverse pass (right → left):
You keep candidates on the right that could be next greater.
You pop smaller/equal ones, so top becomes the next larger candidate.
'''
def next_greater_element_reverse(arr):
    n = len(arr)
    result = [-1] * n
    st = []
    
    for i in range(n-1, -1, -1):
        while st and st[-1] <= arr[i]:
            st.pop()
        if st:
            result[i] = st[-1]    
        st.append(arr[i])
    
    return result
# Example usage
arr = [4, 5, 2, 25]
print(next_greater_element_reverse(arr))

