'''
Several teams are participating in a yearly tournament. To make the contest interesting, 
in each game, the strongest team competes with the weakest team. 
The n teams are labeled from 1 to n, representing their initial rank.
 Rank 1 is the strongest, and Rank n is the weakest team.
Given n teams, return their final contest matches in the form of a string.
We use the parentheses ((, )) for pairing and the commas (,) for partition. 
During the pairing process, in each round, the strategy is needed to make the 
rather strong one pair with the relatively weak one.
'''
'''
Time Complexity: O(n log n)
each pairing creates a new string containing the strings from the previous round. 
Those characters get copied again in later rounds. At any one round, the total number of 
characters being combined is roughly O(n). There are O(log n) rounds because the number of teams 
halves each time.So the total string-building work is O(n log n). 
The final answer itself is only O(n) characters; the extra work comes from rebuilding i
ntermediate strings at every round.


Space Complexity: O(n)
'''
def generate_match_fixture_v1(n):
    return helper_v1(n)

def helper_v1(n, slate=None, result=None):
    if slate is None:
        slate = [str(i) for i in range(1, n+1)]
    if result is None:
        result = []
    
    if n < 2:
        return result.append(slate[0]) 
    
    for i in range(n//2):
        slate[i] = f"({slate[i]},{slate[n-i-1]})"
    helper_v1(n//2, slate[:n//2], result)
    return "".join(result)

def generate_match_fixture_optimal(n):
    return helper_optimal(n)

def helper_optimal(n, slate=None, result=None):
    if slate is None:
        slate = [str(i) for i in range(1, n+1)]
    if result is None:
        result = []
    
    if len(slate) == 1:
        return slate[0]
    
    new_slate = []
    while slate:
        new_slate.append(f"({slate.pop(0)},{slate.pop()})")
    return helper_optimal(len(new_slate), new_slate, result)

print(generate_match_fixture_v1(8))
print(generate_match_fixture_optimal(8))
print(generate_match_fixture_v1(4))
print(generate_match_fixture_optimal(4))
print(generate_match_fixture_v1(2))
print(generate_match_fixture_optimal(2))
#Below test is invalid, because n = 2^x where 1 < x < 20
print(generate_match_fixture_v1(1))
print(generate_match_fixture_optimal(1))
