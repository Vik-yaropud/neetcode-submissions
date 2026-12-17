class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mn = prices[0]
        mp = 0
        p = 0
        for v in prices:
            if mn == v:
                continue
            elif v < mn:
                mn = v
            else:
                p = v - mn
                if p > mp:
                    mp = p
        return mp