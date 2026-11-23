'''
Find Strobogrammatic Numbers
Given a number n, find all the Strobogrammatic numbers of length n.
A Strobogrammatic number is a number that looks the same when rotated 180 degrees.

Example One
{
"n": "2"
}
Output:

["11", "69", "88", "96"]

Example Two
{
"n": "1"
}
Output:

["0", "1", "8"]
Notes
Rotation by 180 degrees is equivalent to looking at the number upside down.
You may return the answer in any order.

Constraints:
1 <= n <= 12
'''

'''
Time Complexity: O(5^(n/2)) for generating all strobogrammatic numbers of length n.
Space Complexity: O(n) for the recursion stack and slate array.
'''

def strobogrammatic_numbers(n):
    return helper(n, n)

def helper(n, length):
    if n == 0:
        return [""]
    if n == 1:
        return ["0", "1", "8"]
    
    prev = helper(n-2, length)
    result = []
    for middle in prev:
        if n != length:
            result.append("0" + middle + "0")
        result.append("1" + middle + "1")
        result.append("6" + middle + "9")
        result.append("8" + middle + "8")
        result.append("9" + middle + "6")
    return result

def strobogrammatic_numbers_optimal(n):
    strobogrammatic_dict = {
        "0": "0",
        "1": "1",
        "6": "9",
        "8": "8",
        "9": "6"
    }

    return helper_optimal(n, strobogrammatic_dict, 0, n-1)

def helper_optimal(n, strobogrammatic_pairs, start, end, slate=None, result=None):
    
    if slate is None:
        slate = [""] * n

    if result is None:
        result = []
    
    if start > end:
        result.append("".join(slate))
        return result

    for digit in strobogrammatic_pairs:
        if start == 0 and digit == "0" and n != 1:
            continue
        
        if start < end:
            slate[start] = digit
            slate[end] = strobogrammatic_pairs[digit]
            helper_optimal(n, strobogrammatic_pairs, start+1, end-1,  slate, result)
        elif start == end:
            if digit in ["0", "1", "8"]:
                slate[start] = digit
                helper_optimal(n, strobogrammatic_pairs, start+1, end-1, slate, result)
    return result

print(strobogrammatic_numbers(2))
print(strobogrammatic_numbers_optimal(2))
print(strobogrammatic_numbers(3))
print(strobogrammatic_numbers_optimal(3))
print(strobogrammatic_numbers(4))
#print(strobogrammatic_numbers_optimal(4))
# print(strobogrammatic_numbers(5))
# print(strobogrammatic_numbers_optimal(5))
# print(strobogrammatic_numbers(6))
# print(strobogrammatic_numbers_optimal(6))
# print(strobogrammatic_numbers(7))
# print(strobogrammatic_numbers_optimal(7))
# print(strobogrammatic_numbers(8))
# print(strobogrammatic_numbers_optimal(8))

