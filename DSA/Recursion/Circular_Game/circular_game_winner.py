'''
There are n friends sitting in a circle and numbered from 1 to n in clockwise order. They are playing a game that has the following rules:
Start the game with the first friend.
Select the kth next friend counting in the clockwise direction from the friend the game started.
Remove the friend selected in the previous step from the game.
If there is still more than one friend left in the circle, go back to step 2 and start the game with the friend immediately next (in the clockwise direction) to the removed friend.
The last friend left in the circle wins the game.

Example:
Input: n = 5, k = 3
Output: 4

Start with friend 1, count k friends clockwise, remove the kth friend, 
and repeat until one friend remains.

Start the game with friend 1 and count three friends in the clockwise direction, i.e., 1, 2, and 3. Remove friend 3.
1 2 _ 4 5
Start the game with friend 4 and count three friends clockwise, i.e., 4, 5, and 1. Remove friend 1.
_ 2 _ 4 5
Start the game with friend 2 and count three friends clockwise, i.e., 2, 4, and 5. Remove friend 5.
_ 2 _ 4 _
Start the game with friend 2 and count three friends clockwise, i.e., 2, 4, and 2. Remove friend 2.
_ _ _ 4 _

Space Complexity: O(n) for the recursion stack. 
Time Complexity: O(n) as each friend is removed exactly once.

'''


def find_the_winner(n, k):
    """
    Args:
     n(int32)
     k(int32)
    Returns:
     int32
    """
    # Write your code here.
    return find_winner_helper(n, k, 0)

def find_winner_helper(n, k, idx, array=None):
    
    if array is None:
        array = [i for i in range(1, n+1)]
        length = len(array)
    
    if len(array) == 1:
        return array[idx]
    
    #Remove the kth element from idx
    kth_idx = idx + k -1
    if kth_idx >= len(array):
        kth_idx = kth_idx % len(array)
    
    array.pop(kth_idx)
    kth_idx = kth_idx % len(array) if kth_idx >= len(array) else kth_idx
    return find_winner_helper(n, k, kth_idx, array)

print(find_the_winner(5, 3))
print(find_the_winner(7, 7))


def find_the_winner_iterative(n, k):
    array = [i for i in range(1, n+1)]
    idx = 0
    while len(array) > 1:
        idx = (idx + k - 1) % len(array)
        array.pop(idx)
    return array[0]

#f(n)=(f(n−1)+k)(modn)
def find_the_winner_math(n, k):
    winner = 1
    '''
    winner = 1: with one friend, friend 1 wins.
    winner - 1: converts the previous winner to a zero-based index.
    Add k: maps the smaller circle’s winner into the larger circle.
    % i: wraps around the circle.
    + 1: converts back to a 1-based position.
    '''
    '''
    Step 1: See the shift in a 5-person game (n = 5, k = 3)
It is much easier to see the math if we number the chairs starting from 0:


    Chairs: 0 1 2 3 4
    Person: A B C D E

    We count 3 people (Chair 0, Chair 1, Chair 2) and eliminate C at Chair 2.

Now the game restarts at D (Chair 3).
Imagine pausing the game and giving the remaining 4 people new chair numbers (0, 1, 2, 3) starting from D:

    Person:                D E A B
    New 4-person chair:    0 1 2 3
    Old 5-person chair:    3 4 0 1

    Look closely at those two rows of chair numbers:

New chair 0 
→
→ (0 + 3) % 5 = Old chair 3
New chair 1 
→
→ (1 + 3) % 5 = Old chair 4
New chair 2 
→
→ (2 + 3) % 5 = Old chair 0
New chair 3 
→
→ (3 + 3) % 5 = Old chair 1


    1-person game (i = 1):
    Only Chair 0 exists, so Chair 0 wins. (winner = 0)

    2-person game (i = 2):
    After 1 person is removed from a 2-person game, the survivor sits in Chair 0 of the 1-person game.
    Where was that seat in the 2-person game? Shift by k = 3:
    (0 + 3) % 2 = 1 
    →
    → Chair 1 wins a 2-person game.

    3-person game (i = 3):
    Whoever wins the 3-person game must end up in the winning seat of the 2-person game (Chair 1).
    Shift Chair 1 by k = 3 in a circle of 3:
    (1 + 3) % 3 = 1 
    →
    → Chair 1 wins a 3-person game.

    4-person game (i = 4):
    Whoever wins the 4-person game must end up in the winning seat of the 3-person game (Chair 1).
    Shift Chair 1 by k = 3 in a circle of 4:
    (1 + 3) % 4 = 0 
    →
    → Chair 0 wins a 4-person game.

    5-person game (i = 5):
    Whoever wins the 5-person game must end up in the winning seat of the 4-person game (Chair 0).
    Shift Chair 0 by k = 3 in a circle of 5:
    (0 + 3) % 5 = 3 
    →
    → Chair 3 wins a 5-person game!

    Since the problem numbers friends starting at 1 instead of 0, Chair 3 is Friend 3 + 1 = 4 (D).
    '''
    winner = 0
    for i in range(2, n+1):
        winner = ((winner  + k) % i )
    return winner + 1

'''
Look at what happens when you call winner_index(5, 3):

Going down (5 → 4 → 3 → 2 → 1):

winner_index(5, 3) asks: "Who wins with 4 people?" 
→
→ calls winner_index(4, 3)
winner_index(4, 3) asks: "Who wins with 3 people?" 
→
→ calls winner_index(3, 3)
winner_index(3, 3) asks: "Who wins with 2 people?" 
→
→ calls winner_index(2, 3)
winner_index(2, 3) asks: "Who wins with 1 person?" 
→
→ calls winner_index(1, 3)
Coming back up (1 → 2 → 3 → 4 → 5) as the recursion returns:

n = 1 returns 0
n = 2 computes (0 + 3) % 2 = 1
n = 3 computes (1 + 3) % 3 = 1
n = 4 computes (1 + 3) % 4 = 0
n = 5 computes (0 + 3) % 5 = 3 (which is friend 3 + 1 = 4)
Aha! The for i in range(2, n + 1) loop in find_the_winner_math is literally just step 2 (the return phase of the recursion) written as a loop so it doesn't use recursion stack space.

Just like Fibonacci (fib(5) calls 4 → 3 → 2 → 1, while the loop computes 1 → 2 → 3 → 4 → 5), any time you convert top-down recursion into a bottom-up loop, the loop runs from the base case (1) up to n (5).
'''

def find_the_winner_math_recursive(n,k):
    array = list(range(1, n+1))
    if n == 1:
        return 1
    else:
        return (find_the_winner_math_recursive(n-1, k) + k - 1) % n + 1
    
print(find_the_winner_iterative(5, 3))
print(find_the_winner_iterative(7, 7))
print(find_the_winner_iterative(1, 1))
print(find_the_winner_math_recursive(5, 3))
print(find_the_winner_math_recursive(7, 7))
print(find_the_winner_math_recursive(1, 1))