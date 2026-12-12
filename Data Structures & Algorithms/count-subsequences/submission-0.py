
class Solution:
    def numDistinct(self, s: str, t: str) -> int:

        # Step 1: Get lengths of both strings
        m = len(s)
        n = len(t)

        # Step 2: Initialize DP table
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Step 3: Empty string can be formed in one way
        for i in range(m + 1):
            dp[i][0] = 1

        # Step 4: Fill the DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):

                # Step 5: If characters match
                if s[i - 1] == t[j - 1]:

                    # Take or skip the current character
                    dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]

                else:

                    # Skip the current character of s
                    dp[i][j] = dp[i - 1][j]

        # Step 6: Return number of distinct subsequences
        return dp[m][n]

        