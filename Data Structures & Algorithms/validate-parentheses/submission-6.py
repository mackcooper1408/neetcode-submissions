class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            "{": "}",
            "[": "]",
            "(": ")"
        }
        seen_stack = list()

        for char in s:
            if pairs.get(char):
                seen_stack.append(char)
            elif seen_stack and pairs.get(seen_stack[-1]) == char:
                seen_stack.pop()
            else:
                return False
        
        return False if seen_stack else True
        