
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        # Step 1: Calculate total sum
        total = sum(nums)

        # Step 2: Check if target is possible
        if abs(target) > total:
            return 0

        # Step 3: Check parity
        if (total + target) % 2 != 0:
            return 0

        # Step 4: Convert Target Sum into Subset Sum
        subset_sum = (total + target) // 2

        # Step 5: Initialize DP array
        dp = [0] * (subset_sum + 1)
        dp[0] = 1

        # Step 6: Traverse each number
        for num in nums:

            # Step 7: Update DP array backwards
            for j in range(subset_sum, num - 1, -1):
                dp[j] += dp[j - num]

        # Step 8: Return number of different ways
        return dp[subset_sum]
