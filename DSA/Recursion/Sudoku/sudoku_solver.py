'''
Given a partially filled two-dimensional array, fill all the unfilled cells such that each row, each column and each 3 x 3 subgrid (as highlighted below by bolder lines) has every digit from 1 to 9 exactly once.

Unfilled cells have a value of 0 on the given board.

Input:
{
"board": [
[8, 4, 9, 0, 0, 3, 5, 7, 0],
[0, 1, 0, 0, 0, 0, 0, 0, 0],
[7, 0, 0, 0, 9, 0, 0, 8, 3],
[0, 0, 0, 9, 4, 6, 7, 0, 0],
[0, 8, 0, 0, 5, 0, 0, 4, 0],
[0, 0, 6, 8, 7, 2, 0, 0, 0],
[5, 7, 0, 0, 1, 0, 0, 0, 4],
[0, 0, 0, 0, 0, 0, 0, 1, 0],
[0, 2, 1, 7, 0, 0, 8, 6, 5]
]
}

Output:

[
[8, 4, 9, 1, 6, 3, 5, 7, 2],
[3, 1, 5, 2, 8, 7, 4, 9, 6],
[7, 6, 2, 4, 9, 5, 1, 8, 3],
[1, 5, 3, 9, 4, 6, 7, 2, 8],
[2, 8, 7, 3, 5, 1, 6, 4, 9],
[4, 9, 6, 8, 7, 2, 3, 5, 1],
[5, 7, 8, 6, 1, 9, 2, 3, 4],
[6, 3, 4, 5, 2, 8, 9, 1, 7],
[9, 2, 1, 7, 3, 4, 8, 6, 5]
]

Time Complexity: O(9 ^ E) where E is the number of empty cells.

At each empty cell, you can branch into up to 9 choices.
If there are E empty cells, tree depth is E.
So total number of branches/nodes is roughly (9^E).

for each empty cell, you do addition work 9+9+9 (checking row, column, and 3x3 subgrid)
So the total work per node is O(27) and the overall time complexity is O(27 * 9^E) 
which simplifies to O(9^E).

Space Complexity: O(E) where E is the number of empty cells, due to the recursion stack.
Auxiliary Space: O(E) where E is the number of empty cells, due to the recursion stack.
'''

def solve_sudoku_puzzle(board):
    """
    Args:
     board(list_list_int32)
    Returns:
     list_list_int32
    """
    # Write your code here.
    sudoku_helper(board)
    return board

def sudoku_helper(board):
    
    #recursive case
    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == 0:
                for num in range(1,10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        '''
                        why backtracking is needed here! Let's take an example what number goes in row 0, col 4
                        The solver scans row by row, so it reaches (row=0, col=3) before (row=0, col=4). In the supplied puzzle, (0,3) is initially empty.
                        Suppose recursion solves (0,3) as 1. Then, at (0,4), it tries digits from 1 to 9:
                        1 is already in the row, so it’s rejected.
                        2 passes the row, column, and 3×3-box checks, so it is locally valid. 
                        The solver places it and calls sudoku_helper(board) to try the remaining cells.
                        If that choice eventually leads to a cell with no valid digit, the recursive call returns False. 
                        The solver resets (0,4) to 0 and tries the next candidate.
                        6 is also locally valid, and it is the value used in the supplied solution.
                        That recursive call is how the solver tests whether a locally valid choice can lead to a complete solution.
                        The important distinction is: is_valid checks whether a number is valid right now, 
                        not whether it guarantees a complete solution.
                        '''
                        if sudoku_helper(board):
                            return True
                        else:
                            board[row][col] = 0
                return False
                

    return True

def is_valid(board, row, col, currDigit):
    #check if the newly added digit is a duplicate in the same column
    for r in range(9):
        if currDigit == board[r][col]:
            return False

    #check if the newly added digit is a duplicate in the same row
    for c in range(9):
        if currDigit == board[row][c]:
            return False

    #check if the newly added digit is a duplcaite within 3*3 subgrid
    '''
    The 3×3 subgrid must start at a multiple of 3, not necessarily at the current 
    cell’s row and column.
    '''
    gridColNum = (col//3) * 3
    gridRowNum = (row//3) * 3
    
    for r in range(gridRowNum,gridRowNum+3):
        for c in range(gridColNum,gridColNum+3):
            if currDigit == board[r][c]:
                return False
    return True

print(solve_sudoku_puzzle(
    [
[8, 4, 9, 0, 0, 3, 5, 7, 0],
[0, 1, 0, 0, 0, 0, 0, 0, 0],
[7, 0, 0, 0, 9, 0, 0, 8, 3],
[0, 0, 0, 9, 4, 6, 7, 0, 0],
[0, 8, 0, 0, 5, 0, 0, 4, 0],
[0, 0, 6, 8, 7, 2, 0, 0, 0],
[5, 7, 0, 0, 1, 0, 0, 0, 4],
[0, 0, 0, 0, 0, 0, 0, 1, 0],
[0, 2, 1, 7, 0, 0, 8, 6, 5]
]))