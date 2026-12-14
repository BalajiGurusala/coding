'''
Implement a function to simplify a given Unix-style file path.
The function should return the canonical path.
It should handle ".", "..", and multiple slashes correctly.

Example:
Input: "/home/"
Output: "/home"

Input: "/../"
Output: "/"

Input: "/home//foo/"
Output: "/home/foo"

Time Complexity: O(n), where n is the length of the path.
Space Complexity: O(n), for the stack.
'''


def unix_path(path: str) -> str:
    stack = []
    parts = path.split('/')
    for part in parts:
        if part == '..':
            if stack:
                stack.pop()
        elif part and part != '.':
            stack.append(part)
    return '/' + '/'.join(stack)

if __name__ == "__main__":
    print(unix_path("/home/"))  # -> "/home"
    print(unix_path("/../"))  # -> "/"
    print(unix_path("/home//foo/"))  # -> "/home/foo"
    print(unix_path("/a/./b/../../c/"))  # -> "/c"
    print(unix_path("/a/../../b/../c//.//"))  # -> "/c"
    print(unix_path("/a//b////c/d//././/.."))  # -> "/a/b/c"
    print(unix_path("/neetcode/practice//...///../courses"))  # -> "/neetcode/practice/courses"