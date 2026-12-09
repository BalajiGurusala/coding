'''
By definition, a special binary string is a binary string with the following two properties:

The number of 0's equals the number of 1's.
For every prefix, the number of 1's >= the number of 0's.
Given a special binary string, return the lexicographically largest resulting string possible after applying a specific move some number of times.

A move consists of choosing two consecutive, non-empty, special substrings of the given string and swapping them.

Example:
Input: "11011000"
Output: "11100100"

Time Complexity: O(N^2)
where N is the length of the binary string.

Space Complexity: O(N^2)
where N is the length of the binary string.
We use recursion to process the special substrings. 
'''


def generate_largest_special(special_string):
    """
    Args:
     special_string(str)
    Returns:
     str
    """
    # Write your code here.
    return helper(special_string)

def helper(s):
    
    if len(s) <= 2:
        return s
    
    count = 0
    start = 0
    result = []
    
    #split in to substrings
    for i, ch in enumerate(s):
        if ch == '1':
            count += 1
        else:
            count -= 1
        
        if count == 0:
            # Recurse on the inner special substring between outer '1' and '0'
            #Divide and Conquer. Special binary string poperty is it always starts with 1 and end with 0
            inner = helper(s[start+1:i])
            #Adding back the outer '1' and '0'
            result.append("1" + inner + "0")
            start = i+1
    # Swapping adjacent special substrings lets us sort top-level pieces descending
    result.sort(reverse=True)
    return "".join(result)


print(generate_largest_special("11011000"))
print(generate_largest_special("111000"))
print(generate_largest_special("1101001100"))