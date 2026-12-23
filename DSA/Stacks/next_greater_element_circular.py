'''
Next Greater Element in a Circular Array Problem

Given a circular array of integers, find the next greater element for each element in the array.
The next greater element of an element x is the first greater element on its right in the array, 
considering the array as circular. arr[n] = arr[0] where n is the length of the array.

Example:
Input: [1, 2, 1]
Output: [2, -1, 2]
Explanation: The next greater element for 1 is 2, for 2 is -1 (no greater element), and for the second 1 is 2.

Time Complexity: O(n)
Space Complexity: O(n)
'''

'''
Approach:
We use a stack to keep track of the elements for which we haven't found the next greater element yet.
We iterate through the array twice (to simulate the circular nature) and update the result array accordingly.
 let's take an example 
 arr = [5,4,3,2,1]
 virtual arr when you multiply 2*n the indexes in reverse order would be 
 9%5, 8%5, 7%5, 6%5, 5%5, 4%5, 3%5, 2%5, 1%5, 0%5 which is [4,3,2,1,0,4,3,2,1,0]
 equivalent array values would be [1,2,3,4,5,1,2,3,4,5]
'''
def next_greater_element_circular(arr):
    n = len(arr)
    res = [-1] * n
    st = []

    for i in range(2*n-1, -1, -1):
        idx = i%n
        num = arr[idx]
        while st and st[-1] <= num:
            st.pop()
        if st:
            res[idx] = st[-1]
        st.append(num)
    return res

# Example usage
arr = [1, 2, 1]
print(next_greater_element_circular(arr))
arr = [3, 8, 4, 1, 2]
print(next_greater_element_circular(arr))
arr = [5, 4, 3, 2, 1]
print(next_greater_element_circular(arr))
arr = [1,2,3,4,3]
print(next_greater_element_circular(arr))

'''
Approach
We use a stack to keep track of the elements for which we haven't found the next greater element yet.
We iterate through the array twice (to simulate the circular nature) and update the result array accordingly.
first loop finds the next greater element for each element considering only the elements to its right in the original array.
second loop handles the circular nature by checking the elements from the beginning of the array.
'''
def next_greater_element(arr):
    n = len(arr)
    st = []

    for i in range(n-1, -1, -1):
        num = arr[i]
        while st and st[-1] <= num:
            st.pop()
        st.append(num)
        
    res = [-1] * n
    for i in range(n-1, -1, -1):
        num = arr[i]
        while st and st[-1] <= num:
            st.pop()
        if st:
            res[i] = st[-1]
        st.append(num)

    return res

# Example usage
arr = [1, 2, 1]
print(next_greater_element(arr))
arr = [3, 8, 4, 1, 2]
print(next_greater_element(arr))
arr = [5, 4, 3, 2, 1]
print(next_greater_element(arr))
arr = [1,2,3,4,3]
print(next_greater_element(arr))