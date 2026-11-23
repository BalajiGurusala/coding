'''
Calculate The Expression
Given a simple mathematical expression, find its result.

The expression only contains non-negative integers, +, -, *, / operators, opening ( and closing ) brackets and empty spaces. Consider / as floor division operator.

Example:
{
  "expression": "3 + 2 * (1 + 1)"
}
Output:

7

Notes
The given expression is always valid.
All the intermediate results are in the range of [-2147483648, 2147483647].
Division by zero never occurs at any intermediate step.
Constraints:

1 <= size of the expression <= 105


Time Complexity: O(n)
Space Complexity: O(n)
'''

from collections import deque

def calculate(expression):
    """
    Args:
     expression(str)
    Returns:
     int32
    """
    # Write your code here.
    queue = deque()
    
    for ch in expression:
        if ch != ' ':
            queue.append(ch)
    queue.append(' ')
        
    return helper(queue)

def helper(queue):
    curr_num = 0
    total = 0
    prev_op = '+'
    prev_num = 0
    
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
            if prev_op == '-':
                total += prev_num
                prev_num = -curr_num
            if prev_op == '*':
                prev_num *= curr_num
            if prev_op == '/':
                prev_num = int(prev_num/curr_num)
            
            if curr_char == ')':
                break
                
            prev_op = curr_char
            curr_num = 0
            
    return total + prev_num


if __name__ == "__main__":
   print(calculate("3 + 2 * (1 + 1)"))
   print(calculate("10 / 2 + 3 * (2 + 1)"))
   print(calculate("5 * (6 + 2) / 4 - 3"))
        
