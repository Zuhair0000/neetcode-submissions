class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 1
        best_profit = 0

        while right in range(len(prices)):
            if prices[right] < prices[left]:
                left = right
            else:
                profit = prices[right] - prices[left]
                if profit > best_profit:
                    best_profit = profit
            right +=1
        return best_profit