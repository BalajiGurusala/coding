''' Given two integers n and k, return all possible combinations of k numbers out of 1 ... n.
For example, if n = 4 and k = 2, a solution is: 4C2 = 6 combinations as below:  
[[2,4], [3,4], [2,3], [1,2], [1,3], [1,4]]
Time Complexity: O(2^n) where n is the length of the array.
Traversal time: O(2ⁿ) in the worst case.
Output construction: result.append(slate[:]) copies k elements for each of C(n,k) results, costing O(k · C(n,k)).
Total time: O(2ⁿ + k · C(n,k)). If you ignore the cost of copying outputs, O(2ⁿ) is a valid traversal bound.
Auxiliary Space Complexity: O(n) due to the recursion stack.
Output Space: O(C(n, k)) for storing all combinations.
Total Space Complexity: O(n + C(n, k)) where n is the length of the array.
'''
def combinations(n, k, i, slate=None, result=None):
    if result is None:
        result = []
    
    if slate is None:
        slate = []
    
    #Backtracking: if the length of slate is equal to k, we can add the slate to the result and return
    if len(slate) == k:
        result.append(slate[:])
        return result

    #Base Case: if the length of n is equal to i, we have reached the end of the array and we can return
    if len(n) == i:
        return
    
    slate.append(n[i])
    combinations(n, k, i+1, slate, result) #Include the current element and move to the next element
    slate.pop()
    combinations(n, k, i+1, slate, result) #Exclude the current element and move to the next element
    
    return result

#print(combinations([1,2,3,4], 2, 0))
print(combinations([1,2,3], 3, 0))

'''For loop implementation: we can use a for loop to iterate through 
the array and include the current element in the slate and move to the next element'''

def combinations_for_loop(n, k, i, slate=None, result=None):
    if result is None:
        result = []
    
    if slate is None:
        slate = []
    
    if len(slate) == k:
        result.append(slate[:])
        return result

    for j in range(i, len(n)):
        slate.append(n[j])
        combinations_for_loop(n, k, j+1, slate, result) #Include the current element and move to the next element
        slate.pop() #Backtrack: remove the current element from the slate and move to the next element
    
    return result

print(combinations_for_loop([1,2,3,4], 2, 0))

def combinations_iter_tools(n, k):
    from itertools import combinations
    return [list(c) for c in combinations(n, k)] 

print(combinations_iter_tools([1,2,3,4], 2))