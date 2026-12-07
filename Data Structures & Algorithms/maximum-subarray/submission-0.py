
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        # Step 1: Initialize current sum and maximum sum
        maxSum = nums[0]
        curSum = 0

        # Step 2: Traverse the array
        for num in nums:

            # Step 3: If current sum becomes negative, reset it
            if curSum < 0:
                curSum = 0

            # Step 4: Add current element
            curSum += num

            # Step 5: Update maximum subarray sum
            maxSum = max(maxSum, curSum)

        return maxSum

        