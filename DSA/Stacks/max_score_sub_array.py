'''
Maximum Score Subarray
Given an array of integers and an integer k, find the contiguous subarray ( such that i<=k<=j ) 
hich has the largest sum and return its sum.

Example:
Input: [-2,1,-3,4,-1,2,1,-5,4]
k = 3
Output: 6
Explanation: The subarray [4,-1,2,1] contains the element at index k=3 and has the largest sum = 6.
Time Complexity: O(n), where n is the number of elements in the array.
Space Complexity: O(1), as we only keep track of the current sum and maximum sum.
'''

def max_score_sub_array(nums, k):
    st = []
    left_span = [0] * len(nums)
    right_span = [0] * len(nums)

    for i, h in enumerate(nums):
        while st and st[-1][1] >= h:
            st.pop()

        if not st:
            left_span[i] = i + 1
        else:
            left_span[i] = i - st[-1][0]

        st.append((i, h))

    st.clear()
    for i in range(len(nums)-1, -1, -1):
        h = nums[i]
        while st and st[-1][1] > h:
            st.pop()

        if not st:
            right_span[i] = len(nums) - i
        else:
            right_span[i] = st[-1][0] - i

        st.append((i, h))

    # Calculate the maximum score subarray containing index k
    max_sum = float('-inf')
    for i in range(len(nums)):
        '''
        left boundary for i is L = i - left_span[i] + 1
        right boundary for i is R = i + right_span[i] - 1
        width is left_span[i] + right_span[i] - 1

        left_span and right_span includes i so you have to subtract 1 to get the correct width of the subarray.
         i - (left_span[i] - 1) and i + (right_span[i] - 1) give the correct left and right boundaries of the subarray. 
        '''
        if i - left_span[i] + 1 <= k <= i + right_span[i] - 1:
            max_sum = max(max_sum, nums[i] * (left_span[i] + right_span[i] - 1))
    return max_sum


print(max_score_sub_array([-2,1,-3,4,-1,2,1,-5,4], 3)) #-->4
print(max_score_sub_array([1,2,3,4,5], 2)) #--> 9
print(max_score_sub_array([5,5,4,5,4,1,1,1], 0)) #--> 20
print(max_score_sub_array([1,4,3,7,4,5], 3)) #--> 15
