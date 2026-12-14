
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        # Step 1: Check total length
        if len(s1) + len(s2) != len(s3):
            return False

        # Step 2: Initialize DP table
        m = len(s1)
        n = len(s2)

        dp = [[False] * (n + 1) for _ in range(m + 1)]

        # Step 3: Empty strings can form empty string
        dp[0][0] = True

        # Step 4: Fill the first column
        for i in range(1, m + 1):
            dp[i][0] = dp[i - 1][0] and s1[i - 1] == s3[i - 1]

        # Step 5: Fill the first row
        for j in range(1, n + 1):
            dp[0][j] = dp[0][j - 1] and s2[j - 1] == s3[j - 1]

        # Step 6: Fill the DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):

                # Current character index in s3
                k = i + j - 1

                # Take character from s1
                if s1[i - 1] == s3[k] and dp[i - 1][j]:
                    dp[i][j] = True

                # Take character from s2
                if s2[j - 1] == s3[k] and dp[i][j - 1]:
                    dp[i][j] = True

        # Step 7: Return final answer
        return dp[m][n]
