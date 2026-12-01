
class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        # Step 1: Store the last occurrence of each character
        last = {}

        for i in range(len(s)):
            last[s[i]] = i

        result = []
        start = 0
        end = 0

        # Step 2: Traverse the string
        for i in range(len(s)):

            # Step 3: Update the ending index
            end = max(end, last[s[i]])

            # Step 4: If current index reaches end, partition is complete
            if i == end:

                # Store the size of current partition
                result.append(end - start + 1)

                # Start the next partition
                start = i + 1

        return result

        