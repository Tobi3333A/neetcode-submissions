class Solution:
    def isValid(self, s: str) -> bool:
        dictt = {
            "{": "}",
            "[": "]",
            "(": ")"
        }
        
        stack = []
        for i in range(len(s) - 1, -1, -1):
            if s[i] not in dictt:
                stack.append(s[i])
            else:
                if not stack or dictt[s[i]] != stack.pop():
                    return False

        return len(stack) == 0
        