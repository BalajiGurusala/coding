''' Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
For example, given n = 3, a solution set is:
["((()))", "(()())", "(())()", "()(())", "()()()"]

O(b^h.h), where b is the branching factor and h is the height of the recursion tree.
b is the branching factor (2) and h is the height(2n) of the recursion tree.
O(2^(2n) * n) = O(4^n * n)

Explanation:
O(b^h · h) is a loose upper bound when a recursion tree has at most b branches per call, 
depth h, and each call may do O(h) work.

The maximum depth is 2n, since a result contains n opening and n closing parentheses.
Each call has at most 2 children: add '(' or ')' so branching factor b = 2.
A full binary tree of depth 2n has O(2^(2n)) = O(4ⁿ) nodes.
If we pessimistically allow O(n) work per node, the bound is O(n · 4ⁿ).

However, this is not tight: the validity checks prune many branches. 
There are only Cₙ valid results, where Cₙ is the nth Catalan number, 
and Cₙ = Θ(4ⁿ / n^(3/2)). Constructing each length-2n output costs O(n), 
so output construction alone costs Θ(n · Cₙ) = Θ(4ⁿ / √n).


Time Complexity: O(4^n / sqrt(n)) where n is the number of pairs of parentheses.
Traversal time: O(4^n / sqrt(n)) in the worst case.
Output construction: result.append(current_string) or result.append(''.join(slate)) copies n characters for each of the Catalan number C_n results, costing O(n · C_n).
Total time: O(4^n / sqrt(n) + n · C_n). If you ignore the cost of copying outputs, O(4^n / sqrt(n)) is a valid traversal bound.


Auxiliary Space Complexity: O(n) due to the recursion stack.
Output Space: O(C_n) for storing all combinations string which is O(n · C_n) in terms of total characters stored.
Total Space Complexity: O(n + n · C_n) where n is the number of pairs of parentheses.
'''

def generate_parentheses_v1(n, current_string='', result=None, open_count=0, close_count=0):
    if result is None:
        result = []
    
    if open_count == n and close_count == n:
        result.append(current_string)
        return result
    
    if open_count < n:
        generate_parentheses_v1(n, current_string + '(', result, open_count + 1, close_count)
    
    if close_count < open_count:
        generate_parentheses_v1(n, current_string + ')', result, open_count, close_count + 1)
    
    return result

def generate_parentheses_v2(n, lp, rp, slate=None, result=None):
    if result is None:
        result = []
    
    if slate is None:
        slate = []
    
    if lp == n and rp == n:
        result.append(''.join(slate))
        return result
    
    if lp < n:
        slate.append('(')
        generate_parentheses_v2(n, lp + 1, rp, slate, result)
        slate.pop()

    # if rp > lp, we cannot add a closing parenthesis because it would be invalid   
    if rp < lp:
        slate.append(')')
        generate_parentheses_v2(n, lp, rp + 1, slate, result)
        slate.pop()
    
    return result


print(generate_parentheses_v1(3))
print(generate_parentheses_v2(3, 0, 0))