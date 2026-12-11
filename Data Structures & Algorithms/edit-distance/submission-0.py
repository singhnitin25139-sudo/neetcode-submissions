
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        # Step 1: Get lengths of both strings
        m = len(word1)
        n = len(word2)

        # Step 2: Initialize DP table
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Step 3: Initialize first column (delete all characters)
        for i in range(m + 1):
            dp[i][0] = i

        # Step 4: Initialize first row (insert all characters)
        for j in range(n + 1):
            dp[0][j] = j

        # Step 5: Fill the DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):

                # If characters are same, no operation needed
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]

                else:
                    # Insert, Delete, or Replace
                    dp[i][j] = 1 + min(
                        dp[i][j - 1],      # Insert
                        dp[i - 1][j],      # Delete
                        dp[i - 1][j - 1]   # Replace
                    )

        # Step 6: Return minimum operations
        return dp[m][n]

        