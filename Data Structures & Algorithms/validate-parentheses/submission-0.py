class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        top = -1
        if not s: # Edge case for empty arrays
            return True
        for char in s:
            if not stack:
                stack.append(char)
            else:
                if char == ')' and stack[top] == '(':
                    stack.pop()
                elif char == '}' and stack[top] == '{':
                    stack.pop()
                elif char == ']' and stack[top] == '[':
                    stack.pop()
                else:
                    stack.append(char)
        
        return not stack