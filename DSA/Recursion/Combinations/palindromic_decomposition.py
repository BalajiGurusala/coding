'''
Find all palindromic decompositions of a given string s.

A palindromic decomposition of string is a decomposition of the string into substrings, 
such that all those substrings are valid palindromes.
Input:
{
"s": "abracadabra"
}
Output:
["a|b|r|a|c|ada|b|r|a", "a|b|r|aca|d|a|b|r|a", "a|b|r|a|c|a|d|a|b|r|a"]

Time Complexity: O(n * 2^n), where n is the length of the string s.
Each character has two choices: either to be concatenated to the current substring or to start a new substring.
Checking if a substring is a palindrome takes O(n) time in the worst case.

Space Complexity: O(n * 2^n), where n is the length of the string s.
The recursion tree can have up to 2^n nodes, and each node can store a slate of length up to n.
'''
def generate_palindromic_decompositions(s):
    """
    Args:
     s(str)
    Returns:
     list_str
    """
    # Write your code here.
    return palindromic_decompositions_helper(s, 0)

def palindromic_decompositions_helper(s, i, slate=None, result=None, last_string=None):
    
    if slate == None:
        slate = []
    
    if result == None:
        result = []
    
    if last_string == None:
        last_string = ''
        
    #backtrack case
    # if(not isPalindrome(last_string)):
    #     return
    
    #base case
    if len(s) == i:
        if(isPalindrome(last_string)):
            result.append("".join(slate))
        return result
    
    #concatenate case
    '''
    Concatenate the current character s[i] to the last_string without adding a '|'.
    This represents the case where the current character is part of the ongoing palindrome substring.
    '''
    slate.append(s[i])
    palindromic_decompositions_helper(s, i+1, slate, result, last_string + s[i])
    slate.pop()
    
    #'|' case
    '''
    Add a '|' before the current character s[i] to start a new palindrome substring.
    This represents the case where the current character starts a new palindrome substring.
    Condition is last_string must be a valid palindrome before starting a new substring.
    '''
    if isPalindrome(last_string):
        slate.append('|')
        slate.append(s[i])
        palindromic_decompositions_helper(s, i+1, slate, result, s[i])
        slate.pop()
        slate.pop()
    
    return result
    
        

def isPalindrome(s):
    if not s:
        return False
    '''
    s[::-1] creates a reversed copy of string s. 
    The slice format is [start:stop:step]; a step of -1 traverses the string backward.
    '''
    return s == s[::-1]

print(generate_palindromic_decompositions('abracadabra'))
print(generate_palindromic_decompositions('racecar'))
print(generate_palindromic_decompositions('aab'))