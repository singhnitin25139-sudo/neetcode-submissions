
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # Step 1: Create an empty set
        seen = set()

        # Step 2: Traverse the array
        for num in nums:

            # Step 3: Check if element already exists
            if num in seen:
                return True

            # Step 4: Add element to the set
            seen.add(num)

        # No duplicate found
        return False

        