'''
Given a string representing a mathematical expression with only addition and subtraction operations, your task is to implement a basic calculator to evaluate it.

Example:
expression = "1 + 2 - 3"
Output: 0

expression = "10 - 5 + 2"
Output: 7

expression = "5 + (3- 2)"
Output: 6

Time Complexity: O(N)
where N is the length of the expression string.
In the worst case, we may need to process each character in the expression once.

Space Complexity: O(N)
where N is the length of the expression string.
We use a deque to store the characters of the expression and the recursion stack for parentheses.
'''


from collections import deque


def evaluate_expression(s):
    """
    Args:
     s(str)
    Returns:
     int32
    """
    # Write your code here.
    
    queue = deque()
    for char in s:
        if char != " ":
            queue.append(char)
    queue.append(" ")
    return helper(queue)

def helper(queue):
    
    prev_op = '+'
    prev_num = 0
    total = 0
    curr_num = 0
    
    while queue:
        curr_char = queue.popleft()
        if curr_char >= '0' and curr_char <= '9':
            curr_num = curr_num * 10 + int(curr_char)

        elif curr_char == '(':
            curr_num = helper(queue)
        else:
            if prev_op == '+':
                total += prev_num
                prev_num = curr_num
                
            elif prev_op == '-':
                total += prev_num
                prev_num = -curr_num
            
            elif prev_op == '*':
                prev_num *= curr_num
            
            elif prev_op == '/':
                prev_num = int(prev_num/curr_num)
            
            if curr_char == ')':
                break
            
            prev_op = curr_char
            curr_num = 0
        
    return total + prev_num
            
print(evaluate_expression("1 + 2 - 3"))
print(evaluate_expression("10 - 5 + 2"))    
print(evaluate_expression("5 + (3- 2)"))
print(evaluate_expression("2 - 2 * 1"))
print(evaluate_expression("2 - (2 / 2)"))