'''
Largest Rectangle in Histogram
Given an array of heights representing the histogram's bar height where the width of each bar is 1, return the area of the largest rectangle in the histogram.

Example:
Input: [2, 1, 5, 6, 2, 3]
Output: 10

Time Complexity: O(n), where n is the number of bars.
Space Complexity: O(n), for the stack.
'''

'''
Logic:
Use a stack to keep track of the indices and heights of the bars.
1) For each bar, if it is lower than the bar at the top of the stack, 
   This means it is creats a hole, so pop from the stack and calculate the area.
   Continue until the stack is empty or the current bar is taller than the top of the stack.
2) Append the current bar to the stack that's popped along with its starting index because 
   shorter bars to the left may extend the width of the rectangle.
3) Repeat the process for all bars in the histogram.
4) Finally, calculate the area for the remaining bars in the stack. len(heights) is used to determine the width of the rectangle for these bars.

Example Explanation:

Input: heights = [2, 1, 5, 2, 3]

0:2   ██
1:1   █
2:5   █████
3:2   ██
4:3   ███

Step-by-step
i=0, h=2
start=0, stack empty → push (0,2)
stack: [(0,2)]
i=1, h=1
Current bar is lower than stack top height 2 → pop:

pop (0,2): width = i - index = 1 - 0 = 1, area = 2*1=2
max=2
update start=0 (carry left boundary)
Now push current as (0,1)
stack: [(0,1)]
Picture idea: bar 1 is shorter, so height 2 rectangle must end before index 1.

i=2, h=5
5 > top height 1 → push (2,5)
stack: [(0,1),(2,5)]
i=3, h=2
Current bar (2) is lower than top height 5 → pop:

pop (2,5): width=3-2=1, area=5
max=5
start=2
Now top is height 1 (not >2), stop popping.
Push (2,2)
stack: [(0,1),(2,2)]
Key meaning of (2,2): height 2 can start from index 2 (extended left from popped bar).

i=4, h=3
3 > top height 2 → push (4,3)
stack: [(0,1),(2,2),(4,3)]
i=5, h=end of histogram (simulate h=0)
Current bar (0) is lower than top height 3 → pop:

pop (4,3): width=5-4=1, area=3
max=5
start=4
Now top is height 2 (not >0), stop popping.
Push (4,0)
stack: [(0,1),(2,2),(4,0)]
Finally, calculate remaining areas in stack:
pop (4,0): width=5-4=1, area=0
pop (2,2): width=5-2=3, area=6
max=6
pop (0,1): width=5-0=5, area=5
max=6

'''
def largest_rectangle(heights):
    stack = []
    max_area = 0
    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            index, height = stack.pop()
            width = i - index
            start = index
            max_area = max(max_area, height * width)
        stack.append((start, h))
    for index, height in stack:
        width = len(heights) - index
        max_area = max(max_area, height * width)
    return max_area

if __name__ == "__main__":
    print(largest_rectangle([2, 1, 5, 6, 2, 3]))  # -> 10
    print(largest_rectangle([2, 4]))  # -> 4
    print(largest_rectangle([6, 2, 5, 4, 5, 1, 6]))  # -> 12
    print(largest_rectangle([1, 1, 1, 1]))  # -> 4
    print(largest_rectangle([4, 2, 0, 3, 2, 5]))  # -> 6
    print(largest_rectangle([2, 3, 3, 2]))  # -> 8
