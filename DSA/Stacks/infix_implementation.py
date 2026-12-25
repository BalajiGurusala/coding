'''
Infix expression implementation using stacks.

This implementation evaluates infix expressions using two stacks:
one for operands and one for operators.

Example:
    expression = "3 + 5 * ( 2 - 8 )"
    result = evaluate_infix(expression)  # Assuming evaluate_infix is the function implemented
    print(result)

what is an infix expression?
An infix expression is a mathematical expression where operators are placed between operands.
For example, "3 + 5" is an infix expression, whereas "+ 3 5" is a prefix expression and "3 5 +" is a postfix expression a.k. RPN.
'''

def infix_evaluation(expression):
    operands = []
    operators = []

    def precedence(op):
        if op in "+-":
            return 1
        if op in "*/":
            return 2
        return 0

    def apply_operator():
        right = operands.pop()
        left = operands.pop()
        op = operators.pop()
        if op == '+':
            operands.append(left + right)
        elif op == '-':
            operands.append(left - right)
        elif op == '*':
            operands.append(left * right)
        elif op == '/':
            operands.append(left / right)

    for token in expression.split():
        if token.isdigit():
            operands.append(int(token))
        elif token in "+-*/":
            while (operators and operators[-1] != '(' and
                   precedence(operators[-1]) >= precedence(token)):
                apply_operator()
            operators.append(token)
        elif token == '(':
            operators.append(token)
        elif token == ')':
            while operators and operators[-1] != '(':
                apply_operator()
            operators.pop()  # Remove '('

    while operators:
        apply_operator()

    return operands[0] if operands else None

print(infix_evaluation("3 + 5 * ( 2 - 8 )")) # Output: -27
print(infix_evaluation("10 + 2 * 6")) # Output: 22  
print(infix_evaluation("100 * ( 2 + 12 ) / 14")) # Output: 100