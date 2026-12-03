
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        # Step 1: Check if total gas is sufficient
        if sum(gas) < sum(cost):
            return -1

        # Step 2: Initialize variables
        total = 0
        start = 0

        # Step 3: Traverse all gas stations
        for i in range(len(gas)):

            # Calculate current gas balance
            total += gas[i] - cost[i]

            # Step 4: If gas becomes negative, reset starting point
            if total < 0:
                start = i + 1
                total = 0

        # Step 5: Return the valid starting gas station
        return start
