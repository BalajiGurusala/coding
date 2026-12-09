'''
Given four non-zero digits, arrange them in a mathematical expression 
using the operators [+, -, *, /] and parentheses ( and ) 
to get the value 24. Return true if the value 24 can be generated and false otherwise.

Example:

{
"digits": [4, 8, 3, 4]
}

Output: 8 * (4 / 4) * 3 = 24
true

Time Complexity: O(4! * 4^3)
Space Complexity: O(4!)


'''



def validate_making_24(digits):
    """
    Args:
     digits(list_int32)
    Returns:
     bool
    """
    # Write your code here.
    ops = ['+', '-', '*', '/']
    return helper(digits, ops)

def helper(digits, ops):
    
    if len(digits) == 1:
        # if digits[0] == 24:
        #     return True
        if abs(digits[0] - 24) < 1e-6:
            return True
        else:
            return False
    i, j = 0,0
    for i in range(len(digits)):
        for j in range(len(digits)):
            if i == j:
                continue
            x = digits[i]
            y = digits[j]
            
            remaining = [digits[k] for k in range(len(digits)) if k != i and k != j]
            
            for op in ops:
                if op == '+':
                    res = x + y
                elif op == '-':
                    res = x - y
                elif op == '*':
                    res = x * y
                elif op == '/':
                    if y == 0:
                        continue
                    res = x / y
                else:
                    continue
            
                if helper(remaining + [res], ops):
                    return True
    
    return False


print(validate_making_24([4, 8, 3, 4]))
print(validate_making_24([1, 1, 1, 1]))
print(validate_making_24([6, 6, 6, 6]))
print(validate_making_24([3, 8, 3, 1])) 
print(validate_making_24([3, 8, 3, 8]))