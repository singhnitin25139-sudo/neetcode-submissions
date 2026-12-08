
class Solution:
    def canJump(self, nums: List[int]) -> bool:

        # Step 1: Initialize the goal as the last index
        goal = len(nums) - 1

        # Step 2: Traverse the array from right to left
        for i in range(len(nums) - 1, -1, -1):

            # Step 3: Check if current index can reach the goal
            if i + nums[i] >= goal:

                # Update the goal to current index
                goal = i

        # Step 4: Check if we can reach index 0
        return goal == 0

        