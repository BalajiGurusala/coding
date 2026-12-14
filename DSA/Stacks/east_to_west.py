'''
Given an array of building heights from east to west, return the indices of the buildings that have a view to the west.
A building has a west view if all the buildings to its left are shorter.

Example:
Input: [4, 2, 3, 1]
Output: [0, 2, 3]

Time Complexity: O(n), where n is the number of buildings.
Space Complexity: O(n), for the result list.
'''

def west_view_buildings(heights):
    result = []
    max_height = float('-inf')
    for i in range(len(heights)-1, -1, -1):
        if heights[i] > max_height:
            result.append(i)
            max_height = heights[i]
    return result[::-1]

if __name__ == "__main__":
    print(west_view_buildings([4, 2, 3, 1]))  # -> [0, 2, 3]
    print(west_view_buildings([1, 3, 2, 4]))  # -> [3]
    print(west_view_buildings([4, 3, 2, 1]))  # -> [0, 1, 2, 3]
    print(west_view_buildings([1, 2, 3, 4]))  # -> [3]