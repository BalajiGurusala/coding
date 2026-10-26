'''''
A digit string is a string consisting of digits 0 through 9 which may contain 
leading zeros. A digit string is called good if the digits at even indices are even and 
the digits at odd indices are prime (2, 3, 5, or 7).

Calculate the total number of good digit strings of a given length n.
'''

'''
Time Complexity: O(10^n) for the recursive solution (v1)
Space Complexity: O(n) for the recursive solution (v1) due to the recursion stack and slate list

Time Complexity: O(1) for the optimal solution (Optimal)
Space Complexity: O(1) for the optimal solution (Optimal)
'''
def count_good_digit_strings_v1(n):
    """
    Args:
     n(int64)
    Returns:
     int32
    """
    # Write your code here.
    prime = [2,3,5,7]
    even = [0,2,4,6,8]
    return count_good_digit_strings_helper(n, prime, even)
    

def count_good_digit_strings_helper(n, prime, even, slate=None):
    
    if slate == None:
        slate = []
    
    #base case
    if len(slate) == n:
        return 1
    
    total_valid = 0
    for digit in range(10):
        if is_valid(len(slate), digit, prime, even):
            slate.append(digit)
            total_valid = total_valid%(10**9+7) + count_good_digit_strings_helper(n, prime, even, slate)
            slate.pop()
    return total_valid%(10**9+7)


def is_valid(idx, num, prime, even):
    #even index
    if idx%2 == 0:
        if num not in even:
            return False
    #odd index
    else:
        if num not in prime:
            return False
    return True

def count_good_digit_strings_optimal(n):

    even_indices = (n+1)//2
    odd_indices = n//2
    
    MOD = (10**9+7)
    
    #Total 5 even numbers can fit in even indices and 4 prime numbers can fit in odd indices
    total_even_combinations = pow(5, even_indices, MOD)
    total_odd_combinations = pow(4, odd_indices, MOD)
    
    return (total_even_combinations * total_odd_combinations)%MOD

print(count_good_digit_strings_optimal(1))
print(count_good_digit_strings_v1(1))
print(count_good_digit_strings_optimal(3))
print(count_good_digit_strings_v1(3))
print(count_good_digit_strings_optimal(4))
print(count_good_digit_strings_v1(4))
print(count_good_digit_strings_optimal(16))
#Below implementation fails for large n due to recursion depth and time complexity
#print(count_good_digit_strings_v1(16))
print(count_good_digit_strings_optimal(0))
print(count_good_digit_strings_v1(0))
                