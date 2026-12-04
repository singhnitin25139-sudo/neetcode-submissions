
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        # Step 1: Check if groups can be formed equally
        if len(hand) % groupSize != 0:
            return False

        # Step 2: Count frequency of each card
        count = Counter(hand)

        # Step 3: Sort the unique card values
        hand.sort()

        # Step 4: Traverse each card
        for card in hand:

            # If this card is already used, skip it
            if count[card] == 0:
                continue

            # Step 5: Form a consecutive group
            for i in range(groupSize):

                # Check if the required card is available
                if count[card + i] == 0:
                    return False

                # Use one occurrence of the card
                count[card + i] -= 1

        return True
