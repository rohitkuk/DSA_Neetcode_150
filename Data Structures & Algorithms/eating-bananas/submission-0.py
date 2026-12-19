import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours_to_eat(k):
            hours  = sum([math.ceil(p/k) for p in piles])
            return hours

        l = 1
        r = max(piles)        
        res = r
        while l<=r:
            mid = (l+r)//2
            hours = hours_to_eat(k=mid)
            if hours <=h:
                res = mid
                r = mid - 1
            else:
                l = mid+1
        
        return res

            