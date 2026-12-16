
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        # Step 1: Initialize DP array
        dp = [0] * (amount + 1)

        # Step 2: Base case
        dp[0] = 1

        # Step 3: Traverse each coin
        for coin in coins:

            # Step 4: Calculate number of combinations
            for j in range(coin, amount + 1):

                dp[j] += dp[j - coin]

        # Step 5: Return total number of combinations
        return dp[amount]
