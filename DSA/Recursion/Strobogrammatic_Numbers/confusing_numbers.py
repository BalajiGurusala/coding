'''
Confusing Number II
Given an integer n, count the number of confusing numbers in the range [1, n] inclusive.

A confusing number is a number formed when a number is rotated by 180 degrees such that after rotation, the new number is different, and each digit of the new number is valid.

When 0, 1, 6, 8 and 9 are rotated by 180 degrees, they become 0, 1, 9, 8 and 6 respectively, which are valid digits.

When 2, 3, 4, 5, and 7 are rotated by 180 degrees, they become invalid.

Example
{
"n": 25
}
Output:

6
The confusing numbers are [6, 9, 10, 16, 18, 19].

Notes
After rotating a number, we can ignore leading zeros. For example, when 600 is rotated by 180 degrees, it becomes 009, which is 9.

Constraints:

1 <= n <= 10^9

'''

'''
Time Complexity: O(n * log(n))
Space Complexity: O(log(n))
'''
def confusing_number_v1(n):
    """
    Args:
     n(int32)
    Returns:
     int32
    """
    # Write your code here.
    rotat_num = {
                0:0,
                1:1,
                2:-1,
                3:-1,
                4:-1,
                5:-1,
                6:9,
                7:-1,
                8:8,
                9:6
                }
    return helper_v1(n, rotat_num)
    
def helper_v1(n, rotat_num):
    count = 0
    for i in range(1, n+1):
        #extract digit and check if it is valid
        curr_num = i
        valid_num = 0
        while curr_num > 0:
            curr_digit = curr_num % 10
            if rotat_num[curr_digit] == -1:
                valid_num = -1
                break
            else:
                valid_num = valid_num * 10 + rotat_num[curr_digit]
            curr_num //= 10
            
        if valid_num == -1:
            continue
        elif valid_num != i:
            count += 1
    return count


'''
Time Complexity: O(5^log(n))
Space Complexity: O(log(n))
'''
def confusing_number_optimal    (n):
    """
    Args:
     n(int32)
    Returns:
     int32
    """
    # Write your code here
    
    rotation_map = {
                    "0":"0",
                    "1":"1",
                    "6":"9",
                    "8":"8",
                    "9":"6"
                    }
                    
    valid_digits = ["0", "1", "6", "8", "9"]


    def is_confusing(s:str) ->bool:
        rotated_chars = []
        for char in reversed(s):
            rotated_chars.append(rotation_map[char])
        rotated_string = "".join(rotated_chars)
        return s!=rotated_string

    
    def helper(curr_num_str, length, count=0):
        
        
        if len(curr_num_str) == length:
            return count
    
        for d in valid_digits:
            
            if curr_num_str == "" and d == '0':
                continue
            
            next_str = curr_num_str + d
            next_val = int(next_str)
            
            if next_val > n:
                continue
            
            if is_confusing(next_str):
                count += 1

            count = helper(next_str, length, count)
        
        return count
    
    #Find the maximum lenght    
    max_len = len(str(n))
    
    return helper("", max_len)


print(confusing_number_v1(20))  # Example usage
print(confusing_number_v1(100))  # Example usage
print(confusing_number_v1(1000))  # Example usage

print(confusing_number_optimal(20))  # Example usage
print(confusing_number_optimal(100))  # Example usage
print(confusing_number_optimal(1000))  # Example usage