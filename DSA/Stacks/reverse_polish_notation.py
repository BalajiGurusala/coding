'''
Implement a function to evaluate the value of an arithmetic expression in Reverse Polish Notation.
Valid operators are +, -, *, and /. Each operand may be an integer or another expression.

Example:
Input: ["2", "1", "+", "3", "*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9

Input: ["4", "13", "5", "/", "+"]
Output: 6
Explanation: (4 + (13 / 5)) = 6

Time Complexity: O(n), where n is the number of tokens.
Space Complexity: O(n), for the stack.
'''

from typing import List

'''
Infix Implementation using Reverse Polish Notation (RPN) evaluation.
The function uses a stack to evaluate the expression by iterating through each token.
Operands are pushed onto the stack, and when an operator is encountered, the top two operands are popped, the operation is performed, and the result is pushed back onto the stack.
At the end, the stack contains the final result of the expression.

example:
Input: ["2", "1", "+", "3", "*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9
'''

def evalRPN(tokens: List[str]) -> int:
        stack = []
        operators = ['*', '+', '-', '/']
        for op in tokens:
            if op in operators:
                if not stack:
                    return 
                op_2 = stack.pop()
                op_1 = stack.pop()
                if op == '+':
                    stack.append(op_1 + op_2)
                elif op == '-':
                    stack.append(op_1 - op_2)
                elif op == '*':
                    stack.append(op_1 * op_2)
                elif op == '/':
                    stack.append(int(op_1 / op_2))
            else:
                stack.append(int(op))
        return stack.pop()

if __name__ == "__main__":  
    print(evalRPN(["2", "1", "+", "3", "*"]))  # -> 9
    print(evalRPN(["4", "13", "5", "/", "+"]))  # -> 6
    print(evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]))  # -> 22