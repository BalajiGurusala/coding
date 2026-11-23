'''
Find Kth Permutation

Given n and k, return the kth permutation sequence of numbers from 1 to n.

Input:
 n = 3, k = 3
 n = 3, k = 1
 n = 3, k = 6

Output:
 "213"
 "123"
 "321"

Time Complexity: O(N!)
Space Complexity: O(N)
'''

def get_kth_permutation(n, k):
    """
    Args:
     n(int32)
     k(int32)
    Returns:
     str
    """
    # Write your code here.
    return helper(n, k)[k-1]

def helper(n, k, used=None, slate=None, result=None):
    
    if slate is None:
        slate = []
    
    if result is None:
        result = []
    
    if used is None:
        used = [False] * (n+1)
        
    if len(slate) == n:
        result.append("".join(map(str, slate)))
        return 
    
    for i in range(1, n+1):
        if used[i]:
            continue
        
        used[i] = True
        slate.append(i)
        helper(n, k, used, slate, result)
        slate.pop()
        used[i] = False
        
    return result
    
    
    
print(get_kth_permutation(3, 3))  # Example usage
print(get_kth_permutation(3, 1))  # Example usage
print(get_kth_permutation(3, 6))  # Example usage