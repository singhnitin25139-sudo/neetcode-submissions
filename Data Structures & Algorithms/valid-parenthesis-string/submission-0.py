
class Solution:
    def checkValidString(self, s: str) -> bool:

        # Step 1: Check parentheses from left to right
        left = 0

        for ch in s:

            if ch == '(' or ch == '*':
                left += 1
            else:
                left -= 1

            # More closing brackets than possible opening brackets
            if left < 0:
                return False

        # Step 2: Check parentheses from right to left
        right = 0

        for ch in reversed(s):

            if ch == ')' or ch == '*':
                right += 1
            else:
                right -= 1

            # More opening brackets than possible closing brackets
            if right < 0:
                return False

        return True

        