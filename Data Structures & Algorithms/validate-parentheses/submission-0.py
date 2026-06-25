class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        for i in s:
            if i == "{" or i == "(" or i == "[":
                stack.append(i)
            else:
                if len(stack) == 0:
                    return False
                temp = stack.pop()
                if i == "}" and temp != "{":
                    return False
                if i == ")" and temp != "(":
                    return False
                if i == "]" and temp != "[":
                    return False
        
        return len(stack) == 0


        