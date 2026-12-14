'''
Car Fleet
Given a target and arrays of positions and speeds of cars, return the number of car fleets that will arrive at the target.

Example:
Input: target = 12, position = [10, 8, 0, 5, 3], speed = [2, 4, 1, 1, 3]
Output: 3

Time Complexity: O(n log n), where n is the number of cars.
Space Complexity: O(n), for the stack.
'''

'''
Logic:
Time is distance / speed.
For the car behind, distance is always larger (it starts farther from target).
If it still has smaller/equal time, it must be moving sufficiently faster to close the gap and meet before (or at) target.

In other words, if a car behind has a time less than or equal to the car in front, it will catch up and form a fleet.
We only need to count the number of distinct fleets, which is done using a stack to track the time of the leading car in each fleet.

The car behind has more distance left.
If its arrival time is still <= the car/fleet ahead, it must be moving fast enough to close the gap and meet before (or at) target.
Once it meets, it can’t pass, so they become one fleet.

If current car’s time is greater than stack[-1], it cannot catch the nearest fleet ahead before target, so it becomes a new fleet.

And if it can’t catch that nearest fleet, it also can’t catch fleets farther ahead (they’re even farther and arrive no later). 
So it won’t join any fleet already represented in the stack.

'''
def car_fleet(pos, speed, target):
    cars = sorted(zip(pos, speed), reverse=True)
    stack = []
    for p, s in cars:
        time = (target - p) / s
        if not stack or time > stack[-1]:
            stack.append(time)
    return len(stack)

if __name__ == "__main__":
    print(car_fleet([10, 8, 0, 5, 3], [2, 4, 1, 1, 3], 12))  # -> 3
    print(car_fleet([0, 4, 2], [2, 1, 3], 10))  # -> 1
    print(car_fleet([3, 5, 7], [3, 2, 1], 12))  # -> 3