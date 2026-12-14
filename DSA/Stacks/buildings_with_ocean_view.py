'''
Buildings With an Ocean View
Given an array of building heights, return the indices of the buildings that have an ocean view.
A building has an ocean view if all the buildings to its right are shorter.

Example:
Input: [4, 2, 3, 1]
Output: [0, 2, 3]

Time Complexity: O(n), where n is the number of buildings.
Space Complexity: O(n), for the result list.
'''

from typing import List


def buildings_with_ocean_view(heights):
    result = []
    max_height = float('-inf')
    for i in range(len(heights) - 1, -1, -1):
        if heights[i] > max_height:
            result.append(i)
            max_height = heights[i]
    return result[::-1]

def findBuildings(heights: List[int]) -> List[int]:
    stack = []
    result = []
    for idx in range(len(heights)-1, -1, -1):
        val = heights[idx]
        if not stack or val > stack[-1][1]:
            stack.append((idx, val))
        else:
            continue
    for idx, val in stack:
        result.append(idx)
    return list(reversed(result))

if __name__ == "__main__":
    print(buildings_with_ocean_view([4, 2, 3, 1]))  # -> [0, 2, 3]
    print(buildings_with_ocean_view([1, 3, 2, 4]))  # -> [3]
    print(buildings_with_ocean_view([4, 3, 2, 1]))  # -> [0, 1, 2, 3]
    print(buildings_with_ocean_view([1, 2, 3, 4]))  # -> [3]

    print(findBuildings([4, 2, 3, 1]))  # -> [0, 2, 3]
    print(findBuildings([1, 3, 2, 4]))  # -> [3]
    print(findBuildings([4, 3, 2, 1]))  # -> [0, 1, 2, 3]
    print(findBuildings([1, 2, 3, 4]))  # -> [3]