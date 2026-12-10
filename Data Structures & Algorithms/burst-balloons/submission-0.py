
class Solution:
    def maxCoins(self, nums: List[int]) -> int:

        # Step 1: Add 1 at both ends
        nums = [1] + nums + [1]

        n = len(nums)

        # Step 2: Initialize DP table
        dp = [[0] * n for _ in range(n)]

        # Step 3: Traverse intervals by length
        for length in range(1, n - 1):

            for left in range(1, n - length):

                right = left + length - 1

                # Step 4: Try every balloon as the last balloon
                for i in range(left, right + 1):

                    # Calculate coins for bursting balloon i last
                    coins = nums[left - 1] * nums[i] * nums[right + 1]

                    # Add coins from left and right subarrays
                    coins += dp[left][i - 1] + dp[i + 1][right]

                    # Step 5: Store maximum coins
                    dp[left][right] = max(dp[left][right], coins)

        # Step 6: Return maximum coins
        return dp[1][n - 2]

