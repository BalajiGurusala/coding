'''
Generate All Combinations With Sum Equal To Target
Given an integer array, generate all the unique combinations of the array numbers 
that sum up to a given target value.
Input: arr = [1,2,3,4], target = 5
Output: [[1,4], [2,3]]
'''

def generate_all_combinations_v1(arr, target):
    return generate_all_combinations_v1_helper(arr, target, 0)

def generate_all_combinations_v1_helper(arr, target, i, slate=None, result=None):
    if slate is None:
        slate = []
        arr.sort()

    if result is None:
        result = []

    if sum(slate) > target or (sum(slate) + sum(arr[i:]) < target):
        return result

    if sum(slate) == target:
        result.append(slate[:])
        return result

    if len(arr) == i:
        return result

    slate.append(arr[i])
    generate_all_combinations_v1_helper(arr, target, i+1, slate, result) #Include the current element and move to the next element
    slate.pop() #Exclude the current element and backtrack
    while i+1 < len(arr) and arr[i] == arr[i+1]:
        i += 1
    generate_all_combinations_v1_helper(arr, target, i+1, slate, result) #Move to the next element without including the current element

    return result


def generate_all_combinations_v2(arr, target):
    """
    Args:
     arr(list_int32)
     target(int32)
    Returns:
     list_list_int32
    """
    # Write your code here.
    return generate_all_combinations_helper(arr, target, 0)

def generate_all_combinations_helper(arr, target, i, tgt_sum=0, slate=None, result=None):
    
    if slate == None:
        slate = []
        arr.sort()
    
    if result == None:
        result = []
    
    if tgt_sum > target or (tgt_sum + sum(arr[i:]) < target):
        return result
    
    if tgt_sum == target:
        result.append(slate[:])
        return result
    
    if len(arr) == i:
        return result
    
    for j in range(i, len(arr)):
        # Skip duplicates to avoid generating the same combination multiple times
        if j>i and arr[j] == arr[j-1]:
            continue
        slate.append(arr[j])
        generate_all_combinations_helper(arr, target, j+1, tgt_sum+arr[j], slate, result)
        num = slate.pop()

    return result

if __name__ == "__main__":
    print(generate_all_combinations_v1([1,2,3,4], 5))
    print(generate_all_combinations_v1([2,3,5,7], 10))
    print(generate_all_combinations_v1([1,1,2,3], 4))
    print(generate_all_combinations_v1([1,2,2,3,3], 5))
    print(generate_all_combinations_v1([2,2,2,2], 4))
    print(generate_all_combinations_v1([1,3,2,2,1], 4))
    print(generate_all_combinations_v1([1,1,1,1,1], 3))

    print(generate_all_combinations_v2([1,2,3,4], 5))
    print(generate_all_combinations_v2([2,3,5,7], 10))
    print(generate_all_combinations_v2([1,1,2,3], 4))
    print(generate_all_combinations_v2([1,2,2,3,3], 5))
    print(generate_all_combinations_v2([2,2,2,2], 4))
    print(generate_all_combinations_v2([1,3,2,2,1], 4))
    print(generate_all_combinations_v2([1,1,1,1,1], 3))
