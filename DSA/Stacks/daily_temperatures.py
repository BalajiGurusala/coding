'''
Daily Temperatures
Given a list of daily temperatures, return a list of the number of days you would have to wait until a warmer temperature.
If there is no future day for which this is possible, put 0 instead.

Example:
Input: [73, 74, 75, 71, 69, 72, 76, 73]
Output: [1, 1, 4, 2, 1, 1, 0, 0]

Time Complexity: O(n), where n is the number of days.
Space Complexity: O(n), for the result list and the stack.
'''

def daily_temperatures(T):
    result = [0] * len(T)
    stack = []
    for i in range(len(T)-1, -1, -1):
        while stack and T[i] >= T[stack[-1]]:
            stack.pop()
        if stack:
            result[i] = stack[-1] - i
        stack.append(i)
    return result

if __name__ == "__main__":
    print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))  # -> [1, 1, 4, 2, 1, 1, 0, 0]
    print(daily_temperatures([30, 40, 50, 60]))  # -> [1, 1, 1, 0]
    print(daily_temperatures([30, 60, 90]))  # -> [1, 1, 0]
    print(daily_temperatures([90, 60, 30]))  # -> [0, 0, 0]
    print(daily_temperatures([70, 71, 72, 69, 68, 73]))  # -> [1, 1, 3, 2, 1, 0]