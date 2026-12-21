'''
Next Greater Element II Problem

Given two arrays arr1 and arr2, find the next greater element for each element in arr1 based on arr2.
The next greater element for an element x in arr1 is the first greater element on the right side of x in arr2.
If no such element exists, the next greater element is -1.

Example:
Input: arr1 = [4, 1, 2], arr2 = [1, 3, 4, 2]
Output: [-1, 3, -1]

Time Complexity: O(n)
Space Complexity: O(n)
'''
def next_greater_element_2_fwd(arr1, arr2):
    st = []
    result = {}
    
    for num in arr2:
        while st and st[-1] < num:
            result[st.pop()] = num
        st.append(num)
    
    while st:
        result[st.pop()] = -1

    return [result[num] for num in arr1]

# Example usage
arr1 = [4, 1, 2]
arr2 = [1, 3, 4, 2]
print(next_greater_element_2_fwd(arr1, arr2))


def next_greater_element_2_rev(arr1, arr2):
    st = []
    result = {}
    
    for num in reversed(arr2):
        while st and st[-1] < num:
            st.pop()
        result[num] = st[-1] if st else -1
        st.append(num)
    
    return [result[num] for num in arr1]

# Example usage
arr1 = [4, 1, 2]
arr2 = [1, 3, 4, 2]
print(next_greater_element_2_rev(arr1, arr2))