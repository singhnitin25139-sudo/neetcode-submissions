
class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        hold = -prices[0]
        sold = 0
        cooldown = 0

        for price in prices:

            prev_hold = hold
            prev_sold = sold
            prev_cooldown = cooldown

            # Buy or continue holding
            hold = max(prev_hold, prev_cooldown - price)

            # Sell the stock
            sold = prev_hold + price

            # Cooldown after selling
            cooldown = max(prev_cooldown, prev_sold)

        return max(sold, cooldown)

        