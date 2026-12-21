'''''
Online Stock Span Problem

The online stock span problem is to calculate the span of stock’s price for all days.
The span of the stock’s price today is defined as the maximum number of consecutive days 
just before the given day, for which the price of the stock on the current day is less than 
or equal to its price on the given day.

Example:
Input: [100, 80, 60, 70, 60, 75, 85]
Output: [1, 1, 1, 2, 1, 4, 6]

Time Complexity: O(n)
Space Complexity: O(n)
'''

def online_stock_span(prices):
    n = len(prices)
    span = [0] * n
    stack = []
    
    for i in range(n):
        while stack and prices[stack[-1]] <= prices[i]:
            stack.pop()
        span[i] = i + 1 if not stack else i - stack[-1]
        stack.append(i)
    
    return span

prices = [100, 80, 60, 70, 60, 75, 85]
print(online_stock_span(prices))

def online_stock_span_v2(prices):
    st = []
    span = [0]*len(prices)
    for i in range(len(prices)):
        day = i+1
        while st and st[-1][0] <= prices[i]:
            st.pop()
        span[i] = day if not st else day - st[-1][1]
        st.append((prices[i],day))
    return span

# Example usage for the second version
print(online_stock_span_v2(prices))
