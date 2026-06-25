from collections import deque
class Solution:
    def isValid(self, s: str) -> bool:

        stack = deque([])

        for i in s:
            if i == "{":
                stack.append(i)
            elif i == "(":
                stack.append(i)
            elif i == "[":
                stack.append(i)
            elif i == "]":
                if len(stack) == 0 or stack.pop() != "[":
                    return False
            elif i == "}":
                if len(stack) == 0 or stack.pop() != "{":
                    return False
            elif i == ")":
                if len(stack) == 0 or stack.pop() != "(":
                    return False
        
        return len(stack) == 0


        