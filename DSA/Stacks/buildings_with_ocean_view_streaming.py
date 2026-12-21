'''
Buildings With Ocean View (Streaming)
Given an array of building heights, return the indices of buildings that have an ocean view.
A building has an ocean view if all the buildings to its right are shorter.
New buildings are added to the right of the array.

Example:
Input: [4, 2, 3, 1]
Output: [0, 2, 3]

Time Complexity: O(n), where n is the number of buildings.
Space Complexity: O(n), for the stack.
'''
def ocean_view_buildings(heights):
    stack = []
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] <= h:
            stack.pop()
        stack.append(i)
    return stack

if __name__ == "__main__":
    print(ocean_view_buildings([4, 2, 3, 1]))  # -> [0, 2, 3]
    print(ocean_view_buildings([1, 3, 2, 4]))  # -> [3]
    print(ocean_view_buildings([4, 3, 2, 1]))  # -> [0, 1, 2, 3]
    print(ocean_view_buildings([1, 2, 3, 4]))  # -> [3]
