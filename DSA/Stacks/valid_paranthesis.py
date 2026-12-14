'''
Implement a function to check if a given string containing only parentheses is valid.
A string is valid if every opening parenthesis has a corresponding closing parenthesis in the correct order.

Example:
Input: "()[]{}"
Output: True

Input: "(]"
Output: False

Time Complexity: O(n), where n is the length of the string.
Space Complexity: O(n), for the  stack.
'''
def is_valid_parentheses(s):
    stack = []
    mapping = {')': '(', ']': '[', '}': '{'}
    for char in s:
        if char in mapping:
            top_element = stack.pop() if stack else '#'
            if mapping[char] != top_element:
                return False
        else:
            stack.append(char)
    return not stack

if __name__ == "__main__":
    print(is_valid_parentheses("()[]{}"))  # -> True
    print(is_valid_parentheses("(]"))      # -> False
    print(is_valid_parentheses("([{}])"))  # -> True
    print(is_valid_parentheses("((()))"))  # -> True
    print(is_valid_parentheses("((())"))   # -> False
    print(is_valid_parentheses(")()"))     # -> False
    print(is_valid_parentheses("({[)]}"))  # -> False
    print(is_valid_parentheses(""))        # -> True    