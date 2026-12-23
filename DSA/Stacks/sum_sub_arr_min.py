'''
Sum of Subarray Minimums Problem

Given an array of integers, find the sum of the minimum element of all subarrays.

Example:
Input: [3, 1, 2, 4]
Output: 17
Explanation: Subarrays are [3], [3,1], [3,1,2], [3,1,2,4], [1], [1,2], [1,2,4], [2], [2,4], [4]
Minimums are 3, 1, 1, 1, 1, 1, 1, 2, 2, 4
Sum is 17

Time Complexity: O(n)
Space Complexity: O(n)
'''

import glob
from threading import local


def sum_sub_arr_min_bf(arr):
    n = len(arr)
    total = 0
    for i in range(n):
        min_val = arr[i]
        for j in range(i, n):
            min_val = min(min_val, arr[j])
            total += min_val
    return total

# Example usage
arr = [3, 1, 2, 4]
print(sum_sub_arr_min_bf(arr))
arr = [7,3,1]
print(sum_sub_arr_min_bf(arr))

def sum_sub_arr_min_linear(arr):
    st = []
    local_ans = [0] * len(arr)

    for i in range(len(arr)):
        while st and st[-1][0] >= arr[i]:
            st.pop()

        if not st:
            span = i + 1
            local_ans[i] += arr[i] * span
        else:
            span = i - st[-1][1]
            local_ans[i] += arr[i] * span + local_ans[st[-1][1]]
        
        
        st.append((arr[i], i))

    return sum(local_ans)

# Example usage
arr = [3, 1, 2, 4]
print(sum_sub_arr_min_linear(arr))
arr = [7,3,1]
print(sum_sub_arr_min_linear(arr))