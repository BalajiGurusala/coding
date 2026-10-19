'''
Given a string containing wildcard characters '?', generate all possible binary strings by replacing each '?' with '0' or '1'.

Input:
{
 "string": "1?0?"
}

Output:
[
 "1000",
 "1001",
 "1100",
 "1101"
]

Time Complexity: O(2^N) where N is the number of wildcard characters.
Space Complexity: O(N) due to the recursion stack.
'''

def strings_from_wild(string):
    """
    Args:
     string(str)
    Returns:
     list_str
    """

    result = []
    def helper(s, index):
        if index == len(s):
            result.append("".join(s))
            return
        if s[index] == '?':
            for char in '01':
                s[index] = char
                helper(s, index + 1)
                #s[index] = '?'
        else:
            helper(s, index + 1)
    helper(list(string), 0)
    return result

print(strings_from_wild("1?0?"))
print(strings_from_wild("??"))