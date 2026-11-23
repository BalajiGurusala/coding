'''
You are given a dictionary set dictionary that contains dictionaryCount distinct words and a matrix mat of size n * m.
Your task is to find all possible words that can be formed by a sequence of adjacent characters in the matrix mat.
Note that we can move to any of 8 adjacent characters, but a word should not have multiple instances of the same cell of the matrix.

Input:
{
"dictionary": ["bst", "heap", "tree"],
"mat": ["bsh", "tee", "arh"]
}

Output:
["bst", "tree"]

Input constraints:
- 1 <= dictionaryCount <= 1000
- 1 <= n, m <= 100000
- Each word in the dictionary and each row in the matrix contains only lowercase English letters.
'''

def boggle_solver_v1(dictionary, mat):
    result = []
    # Convert matrix rows to lists of characters so they are mutable if needed, 
    # or just index them directly.
    for word in dictionary:
        found = False
        for r in range(len(mat)):
            for c in range(len(mat[0])):
                if mat[r][c] == word[0]:
                    if dfs_v1(mat, word, 0, r, c, set(), []):
                        if word not in result:
                            result.append(word)
                        found = True
                        break
            if found:
                break
    return result

def dfs_v1(mat, word, w_idx, r, c, visited, slate):
    # Base case: if we matched all characters in the word
    if w_idx == len(word):
        return True
    
    # Boundary and visited checks
    if (r < 0 or c < 0 or r >= len(mat) or c >= len(mat[0]) or 
        (r, c) in visited or mat[r][c] != word[w_idx]):
        return False
    
    # Mark current cell as visited
    visited.add((r, c))
    
    # Explore all 8 possible directions (up, down, left, right, diagonals)
    row_dirs = [-1, -1, -1, 0, 0, 1, 1, 1]
    col_dirs = [-1, 0, 1, -1, 1, -1, 0, 1]
    
    for i in range(8):
        next_r = r + row_dirs[i]
        next_c = c + col_dirs[i]
        if dfs_v1 (mat, word, w_idx + 1, next_r, next_c, visited, slate):
            visited.remove((r, c)) # Backtrack
            return True
            
    # Backtrack
    visited.remove((r, c))
    return False

print(boggle_solver_v1(["bst", "heap", "tree"], ["bsh", "tee", "arh"]))

'''
Time Complexity: O(N * M * 8^L)
where N is the number of rows, M is the number of columns, and L is the maximum length of a word in the dictionary.
The 8^L factor comes from exploring all 8 directions for each character in the word.

Space Complexity: O(N * M + L)
where N is the number of rows, M is the number of columns, and L is the maximum length of a word in the dictionary.
The N * M factor comes from the visited set, and the L factor comes from the recursion stack.
'''
def boggle_solver_optimal(dictionary, mat):
    
    result = []
    rows = len(mat)
    cols = len(mat[0])
    
    #Build a Trie
    TRIE_END = '#'
    trie = {}

    for word in dictionary:
        node = trie
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node[TRIE_END] = word #store the full word at the end node
    
      # Explore all 8 possible directions (up, down, left, right, diagonals)
    row_dirs = [-1, -1, -1, 0, 1, 1, 1, 0]
    col_dirs = [-1, 0, 1, 1, 1,  0, -1, -1]

    def dfs_optimal(r, c, node, visited):
        
        char = mat[r][c]
        
        if char not in node:
            return # Prune branch instantly if character is not a valid prefix in Trie
        
        next_node = node[char]
        
        # 1. When we find a word, add it AND delete the end marker so we never match it again
        if TRIE_END in next_node:
            result.append(next_node.pop(TRIE_END))
        
        
        # 2. Only keep exploring neighbors if there are still longer words down this Trie branch
        if next_node:
            for i in range(8):
                next_r = r + row_dirs[i]
                next_c = c + col_dirs[i]
                
                # Boundary and visited checks
                if (next_r < 0 or next_c < 0 or next_r >= len(mat) or next_c >= len(mat[0]) or 
                    (next_r, next_c) in visited) :
                        continue
                    
                visited.add((next_r,next_c))
                dfs_optimal(next_r, next_c, next_node, visited)
                visited.remove((next_r, next_c)) # Backtrack
                
                # If our recursive call emptied out next_node, stop checking remaining directions!
                if not next_node:
                    break
        
        # 3. Dynamic Trie Pruning: if next_node is now empty, delete this character branch!
        if not next_node:
            del node[char]
    
    for r in range(rows):
        for c in range(cols):
            if not trie:
                return result
            visited = {(r,c)}
            dfs_optimal(r, c, trie, visited)

    return list(result)
                        
                
print(boggle_solver_optimal(["bst", "heap", "tree"], ["bsh", "tee", "arh"]))