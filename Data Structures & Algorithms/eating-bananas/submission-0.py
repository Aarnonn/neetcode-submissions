class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # k can be at most max(piles)
        hi = max(piles)
        lo = 1

        while lo < hi:
            k = (hi-lo) // 2 + lo
            if (self.canFinish(piles, h, k)): 
                hi = k
            else:
                lo = k + 1

        return lo

    def canFinish(self, piles: List[int], h: int, k: int) -> bool:
        hours_spent = 0
        for bananas in piles:
            hours_spent += math.ceil(bananas/k)
        return hours_spent <= h
        
        # can be one line: "return sum(math.ceil(p / k) for p in piles) <= h"