class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        holding = -prices[0]
        sold = float("-inf")
        resting = 0
        for i in range(1, len(prices)):
            price = prices[i]
            holding, sold, resting = max(holding, resting - price), holding + price, max(resting, sold)

        return max(resting, sold)
