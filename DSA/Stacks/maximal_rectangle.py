'''
Given a row x cols binary matrix, find the area of the largest rectangle containing only 1's and return its area.

Input: A binary matrix of size row x cols.
Output: The area of the largest rectangle containing only 1's.
Example:
Input:
[
  ["1","0","1","0","0"],
  ["1","0","1","1","1"],
  ["1","1","1","1","1"],
  ["1","0","0","1","0"]
]
Output: 6
Heights representation of the matrix: 
[
  [1,0,1,0,0],
  [2,0,2,1,1],
  [3,1,3,2,2],
  [4,0,0,3,0]
]
'''

def maximal_rectangle(matrix):
    if not matrix or not matrix[0]:
        return 0
    
    row, col = len(matrix), len(matrix[0])
    heights = [0] * col
    max_area = 0

    for i in range(row):
        for j in range(col):
            heights[j] = heights[j] + 1 if matrix[i][j] == "1" else 0
        max_area = max(max_area, largest_rectangle_area(heights))
    
    return max_area

def largest_rectangle_area(heights):
    stack = []
    max_area = 0
    left_span = [0] * len(heights)
    right_span = [0] * len(heights)

    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] >= h:
            stack.pop()

        if not stack:
            left_span[i] = i + 1
        else:
            left_span[i] = i - stack[-1]

        stack.append(i)

    stack.clear()
    for i in range(len(heights)-1, -1, -1):
        h = heights[i]
        while stack and heights[stack[-1]] > h:
            stack.pop()

        if not stack:
            right_span[i] = len(heights) - i
        else:
            right_span[i] = stack[-1] - i

        stack.append(i)

    for i in range(len(heights)):
        max_area = max(max_area, heights[i] * (left_span[i] + right_span[i] - 1))

    return max_area

print(maximal_rectangle([
  ["1","0","1","0","0"],
  ["1","0","1","1","1"],
  ["1","1","1","1","1"],
  ["1","0","0","1","0"]
]))

print(maximal_rectangle([
  ["0"]
]))