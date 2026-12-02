
class Solution:
    def jump(self, nums: List[int]) -> int:

        # Step 1: Initialize variables
        jumps = 0
        current_end = 0
        farthest = 0

        # Step 2: Traverse the array
        for i in range(len(nums) - 1):

            # Step 3: Find the farthest index reachable
            farthest = max(farthest, i + nums[i])

            # Step 4: If current jump range is completed
            if i == current_end:

                # Take one jump
                jumps += 1

                # Update the current jump range
                current_end = farthest

        return jumps

        