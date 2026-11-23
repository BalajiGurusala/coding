

'''
Remove Invalid Parentheses

Given a string containing parentheses and lowercase English letters, remove the minimum number of invalid parentheses to make the input string valid.
Return all possible results.

Input:
 "()())()"
 "(a)())()"
 ")("

Output:
 ["()()()", "(())()"]
 ["(a)()()", "(a())()"]
 [""]

 Time Complexity: O(2^N)
 Space Complexity: O(N)
'''

def remove_invalid_parentheses(expression):
    """
    Args:
     expression(str)
    Returns:
     list_str
    """
    # Write your code here.
    #Find number of left parenthesis and right parenthesis to determine remaining paranthesis
    
    left_p, right_p = 0,0
    for char in expression:
        if char == '(':
            left_p += 1
        elif char == ')':
            if left_p > 0:
                left_p -= 1
            else:
                right_p += 1
    
    return remove_invalid_parentheses_helper(expression, 0, 0, left_p, right_p)

def remove_invalid_parentheses_helper(expression, idx, open_count, left_p, right_p, slate=None, result=None):
    
    if slate is None:
        slate = []
    
    if result is None:
        result = []
    
    if idx == len(expression):
        if open_count == 0 and left_p == 0 and right_p == 0:
            result.append("".join(slate))
        return result
    
    
    char = expression[idx]
    
    # Choice 1: DISCARD (Only if we didn't just KEEP the exact same character)
    if not slate or slate[-1] != char:
        if char == '(' and left_p > 0:
            remove_invalid_parentheses_helper(expression, idx+1, open_count, left_p-1, right_p, slate, result)
        elif char == ')' and right_p > 0:
            remove_invalid_parentheses_helper(expression, idx+1, open_count, left_p, right_p-1, slate, result)
            
    #choice 2: Keep
    slate.append(char)
    if char not in ('(', ')'):
        remove_invalid_parentheses_helper(expression, idx+1, open_count, left_p, right_p, slate, result)
    elif char == '(':
        remove_invalid_parentheses_helper(expression, idx+1, open_count+1, left_p, right_p, slate, result)
    elif char == ')' and open_count > 0:
        remove_invalid_parentheses_helper(expression, idx+1, open_count-1, left_p, right_p, slate, result)

    slate.pop()
    
    return result


print(remove_invalid_parentheses("()())()"))
print(remove_invalid_parentheses("(a)())()"))
print(remove_invalid_parentheses(")("))
print(remove_invalid_parentheses(""))