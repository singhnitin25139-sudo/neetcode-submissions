
class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        # Step 1: Initialize three flags
        x = False
        y = False
        z = False

        # Step 2: Traverse all triplets
        for a, b, c in triplets:

            # Step 3: Ignore triplets exceeding target
            if a > target[0] or b > target[1] or c > target[2]:
                continue

            # Step 4: Check which target values are achieved
            if a == target[0]:
                x = True

            if b == target[1]:
                y = True

            if c == target[2]:
                z = True

        # Step 5: All three target values must be achieved
        return x and y and z
