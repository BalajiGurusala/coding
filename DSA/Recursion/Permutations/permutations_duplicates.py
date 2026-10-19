'''
Given a collection of numbers that might contain duplicates, return all possible permutations.
For example, given [1,1,2], the permutations are:
[1,1,2], [1,2,1], and [2,1,1].
'''

'''
Time Complexity: O(n*n!) where n is the length of the array.
Input Space: O(n) where n is the length of the array.
Auxiliary Space: O(n) due to the recursion stack.
Output Space: O(n*n!) for storing all permutations.
Total Space Complexity: O(n * n!) where n is the length of the array.

v2: Auxiliary space is O(n) for the recursion stack and slate (plus sorting workspace).
v1: Because current_string + ... creates a new string at each recursive level, 
active calls can retain strings totaling O(n²) auxiliary space.

'''

'''
In Python, strings are immutable, so: current_string + str(array[i])
creates a new string; it does not modify current_string. The current call keeps its 
original string while the recursive call receives the new, longer one.
Along a recursion path, those strings have lengths up to n, 
so their combined live storage can be O(n²), assuming each element’s 
string representation is constant-sized. The strings appended to result are output space, 
counted separately.
'''
def permutations_no_repetition_duplicates_v1(n,array, current_string='', result=None, used=None):
    if result is None:
        result = []

    if used is None:
        used = [False] * len(array)
        array.sort() # sort the array to handle duplicates

    if n == 0:
        result.append(current_string)
        return result

    for i in range(len(array)):
        if not used[i]:
            if i > 0 and array[i] == array[i-1] and not used[i-1]:
                continue
            used[i] = True
            permutations_no_repetition_duplicates_v1(n-1, array, current_string + str(array[i]), result, used)
            used[i] = False
    return result

print(permutations_no_repetition_duplicates_v1(3, [1,2,1]))

'''
Time Complexity: O(n!) where n is the length of the array.
Space Complexity: O(n) due to the recursion stack.
Space complexity is due to the recursion stack.
'''
def permutations_no_repetition_duplicates_v2(n,array, slate=None, result=None, used=None):
    if result is None:
        result = []

    if used is None:
        used = [False] * len(array)
        array.sort() # sort the array to handle duplicates

    if slate is None:
        slate = []

    if n == 0:
        result.append(''.join(map(str, slate)))
        return result

    for i in range(len(array)):
        if not used[i]:
            if i > 0 and array[i] == array[i-1] and not used[i-1]:
                continue
            used[i] = True
            slate.append(array[i])
            permutations_no_repetition_duplicates_v2(n-1, array, slate, result, used)
            slate.pop()
            used[i] = False
    return result

print(permutations_no_repetition_duplicates_v2(3, [1,2,1]))