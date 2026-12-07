'''
Word Search
Given a two-dimensional board of characters and a string, check whether the string exists in the board or not.
The word can be constructed from the letters of sequentially adjacent cells.

Any two cells sharing a side in common are considered adjacent.

Example:
board = [
  ['A','B','C','E'],
  ['S','F','C','S'],
  ['A','D','E','E']
]
word = "ABCCED"
Output: True

board = [
  ['h', 'e', 'o'],
  ['l', 'l', 'o']   
]
word = "hello"
Output: True
'''

'''
Time Complexity: O(M * N * 3^L)
where M is the number of rows, N is the number of columns, and L is the length of the word.
In the worst case, we may need to explore 3 directions for each character in the word for each cell in the board.

Space Complexity: O(M * N)
where M is the number of rows and N is the number of columns.
We use an auxiliary matrix of the same size as the board to keep track of visited cells.
'''
def word_search(board, word):
    """
    Args:
     board(list_str)
     word(str)
    Returns:
     bool
    """
    # Write your code here.
    
    return helper(board, word, 0, 0, 0)

def helper(board, word, idx, row_idx, col_idx, used=None):
    
    if used is None:
        rows = len(board)
        cols = len(board[0])
        used = [[False] * cols for _ in range(rows)]

    if idx == len(word):
        return True
    
    char = word[idx]
    #check all adjacent cells if char is present
    #1)row_idx, col_idx-1 2)Row_idx-1, col_idx - 1 3)row_idx - 1, col_idx 4) row_idx - 1, col_idx + 1
    #5)row_id, col_idx+1 6) row_idx+1, col_idx+1 7)row_idx+1, col_idx+1 8) row_idx+1, col_idx
    
    for i in range(len(board)):
        for j in range(len(board[i])):
            if used[i][j] or char != board[i][j]:
                continue
            if (idx == 0 or (i == row_idx or i == row_idx -1 or i == row_idx+1) and (j == col_idx or j == col_idx-1 or j == col_idx+1)):
                used[i][j] = True
                if helper(board, word, idx+1, i, j, used):
                    return True
                used[i][j] = False #backtrack
    return False

print(word_search([
  ['A','B','C','E'],
  ['S','F','C','S'],
  ['A','D','E','E']
], "ABCCED"))

print(word_search([
  ['h', 'e', 'o'],
  ['l', 'l', 'o']   
], "hello")) 


#Removed Diagnoal cells, only orthogonal moves allowed
'''
Time Complexity: O(M * N * 3^L)
where M is the number of rows, N is the number of columns, and L is the length of the word.
In the worst case, we may need to explore 3 directions for each character in the word for each cell in the board.
Space Complexity: O(M * N)
where M is the number of rows and N is the number of columns.
We use an auxiliary matrix of the same size as the board to keep track of visited cells.
'''
def word_search_v2(board, word):
    """
    Args:
     board(list_str)
     word(str)
    Returns:
     bool
    """
    # Write your code here.
    
    if not word:
        return True
    
    if not board or not board[0]:
        return False
        
    #check all adjacent cells (orthogonal only i.e no diagnol) if char is present
    #1)row_idx, col_idx-1 2)row_idx - 1, col_idx
    #5)row_id, col_idx+1  8) row_idx+1, col_idx
    directions = [ (-1,0), 
                  (0,-1),  (0, 0), (0,1),
                  (1,0)
                 ]
    rows = len(board)
    cols = len(board[0])
    
    for i in range(rows):
        for j in range(cols):
            if board[i][j] == word[0]:
                if helper_v2(board, word, directions, 0, i, j):
                    return True 
    return False

def helper_v2(board, word, directions, idx, row_idx, col_idx, used=None):
    
    rows = len(board)
    cols = len(board[0])
    if used is None:
        used = [[False] * cols for _ in range(rows)]

    if idx == len(word):
        return True
    
    char = word[idx]
    for r, c in directions:
        nr, nc = row_idx+r, col_idx+c
        if 0 <= nr < rows and 0 <= nc < cols and not used[nr][nc] and char == board[nr][nc]:
            used[nr][nc] = True
            if helper_v2(board, word, directions, idx+1, nr, nc, used):
                return True
            used[nr][nc] = False #backtrack
    return False
    

print(word_search_v2([
  ['A','B','C','E'],
  ['S','F','C','S'],
  ['A','D','E','E']
], "ABCCED"))

print(word_search_v2([
  ['h', 'e', 'o'],
  ['l', 'l', 'o']   
], "hello")) 
        
