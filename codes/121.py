class Solution:
    def maxProfit(self, prices: list[int]) -> int: # in leetcode you should replace list with List
        max_profit = 0
        buy = prices[0]

        for day in prices:
            if buy > day:
                buy = day
                continue
            elif max_profit < day - buy:
                max_profit = day - buy

        return max_profit