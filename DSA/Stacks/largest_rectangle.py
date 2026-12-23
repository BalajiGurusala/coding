'''
Largest Rectangle in Histogram a.k.a maximum rectangle in skyline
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
Picture idea: bar 1 is shorter, so height 2 rectangle must end before index 1. Height 1 introduced at index 1 can potentially extend to the left.
a hole. The popped bar's rectangle ends here, and the current shorter bar creates a new potential rectangle starting from the left boundary of the popped bar.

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
def largest_rectangle_optimal(heights):
    stack = []
    max_area = 0
    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            index, height = stack.pop()
            '''
            Calculate the area for the popped bar.
            The width is determined by the distance from the current index to the index where this bar started.
            '''
            width = i - index
            '''
            Update the start index for the next potential rectangle.
            This ensures that the current bar can extend to the left as far as the popped bar did.
            '''
            start = index
            max_area = max(max_area, height * width)
        stack.append((start, h))

    '''
    After the main loop ends, bars left in stack never found a smaller bar on their right.
    The width of the rectangle for these bars extends to the end of the histogram.
    '''
    for index, height in stack:
        '''
        after the main loop ends, bars left in stack never found a smaller bar on their right.
        The width of the rectangle for these bars extends to the end of the histogram.
        '''
        width = len(heights) - index
        max_area = max(max_area, height * width)
    return max_area

'''
heights = [2, 1, 5, 2, 3]

0:2   ██
1:1   █
2:5   █████
3:2   ██
4:3   ███

Perfect — here is **v2** explained in the same step-by-step style for:

`heights = [2, 1, 5, 2, 3]`

```
0:2   ██
1:1   █
2:5   █████
3:2   ██
4:3   ███
```

Using `largest_rectangle_v2` in `largest_rectangle.py`

---

### Pass 1: build `left_span` (distance to previous smaller)

`left_span = [0,0,0,0,0]`, `st = []`  (stack stores `(index,height)`)

**i=0, h=2**  
stack empty → `left_span[0]=1`  
push `(0,2)`  
`st=[(0,2)]`

**i=1, h=1**  
pop while `>= h`: pop `(0,2)`  
stack empty → `left_span[1]=2`  
push `(1,1)`  
`st=[(1,1)]`

**i=2, h=5**  
top `(1,1)` is not `>=5`  
`left_span[2]=2-1=1`  
push `(2,5)`  
`st=[(1,1),(2,5)]`

**i=3, h=2**  
pop while `>=2`: pop `(2,5)`  
top `(1,1)` not `>=2`  
`left_span[3]=3-1=2`  
push `(3,2)`  
`st=[(1,1),(3,2)]`

**i=4, h=3**  
top `(3,2)` not `>=3`  
`left_span[4]=4-3=1`  
push `(4,3)`  
`st=[(1,1),(3,2),(4,3)]`

✅ `left_span = [1,2,1,2,1]`

---

### Pass 2: build `right_span` (distance to next smaller)

⚠️ reset stack first: `st=[]`  
`right_span=[0,0,0,0,0]`

Iterate from right to left (`i=4..0`):

**i=4, h=3**  
stack empty → `right_span[4]=5-4=1`  
push `(4,3)`  
`st=[(4,3)]`

**i=3, h=2**  
pop while `>2`: pop `(4,3)`  
stack empty → `right_span[3]=5-3=2`  
push `(3,2)`  
`st=[(3,2)]`

**i=2, h=5**  
top `(3,2)` not `>5`  
`right_span[2]=3-2=1`  
push `(2,5)`  
`st=[(3,2),(2,5)]`

**i=1, h=1**  
pop while `>1`: pop `(2,5)`, pop `(3,2)`  
stack empty → `right_span[1]=5-1=4`  
push `(1,1)`  
`st=[(1,1)]`

**i=0, h=2**  
top `(1,1)` not `>2`  
`right_span[0]=1-0=1`  
push `(0,2)`  
`st=[(1,1),(0,2)]`

✅ `right_span = [1,4,1,2,1]`

---
### Final area per bar

Formula:  
`area[i] = heights[i] * (left_span[i] + right_span[i] - 1)`

- i=0: `2*(1+1-1)=2`
- i=1: `1*(2+4-1)=5`
- i=2: `5*(1+1-1)=5`
- i=3: `2*(2+2-1)=6`
- i=4: `3*(1+1-1)=3`

✅ `max_area = 6`
'''
def largest_rectangle_v2(heights):
    st = []
    n = len(heights)    
    left_span = [0] * n
    right_span = [0] * n

    for i, h in enumerate(heights):
        while st and st[-1][1] >= h:
            st.pop()

        if not st:
            left_span[i] = i + 1
        else:
            left_span[i] = i - st[-1][0]

        st.append((i, h))

    st.clear()  # Clear the stack before the second pass for right_span calculation
    for i in range(n-1, -1, -1):
        h = heights[i]
        while st and st[-1][1] > h:
            st.pop()

        if not st:
            right_span[i] = n - i
        else:
            right_span[i] = st[-1][0] - i

        st.append((i, h))

    max_area = 0
    for i in range(n):
        max_area = max(max_area, heights[i] * (left_span[i] + right_span[i] - 1))
    return max_area

if __name__ == "__main__":
    print(largest_rectangle_optimal([2, 1, 5, 6, 2, 3]))  # -> 10
    print(largest_rectangle_optimal([2, 4]))  # -> 4
    print(largest_rectangle_optimal([6, 2, 5, 4, 5, 1, 6]))  # -> 12
    print(largest_rectangle_optimal([1, 1, 1, 1]))  # -> 4
    print(largest_rectangle_optimal([4, 2, 0, 3, 2, 5]))  # -> 6
    print(largest_rectangle_optimal([2, 3, 3, 2]))  # -> 8

    print("Testing largest_rectangle_v2:")
    print(largest_rectangle_v2([2, 1, 5, 6, 2, 3]))  # -> 10
    print(largest_rectangle_v2([2, 4]))  # -> 4
    print(largest_rectangle_v2([6, 2, 5, 4, 5, 1, 6]))  # -> 12
    print(largest_rectangle_v2([1, 1, 1, 1]))  # -> 4
    print(largest_rectangle_v2([4, 2, 0, 3, 2, 5]))  # -> 6
    print(largest_rectangle_v2([2, 3, 3, 2]))  # -> 8
