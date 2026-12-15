class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # if h == len(piles), k = max(piles)
        # if h > len(piles)
        #    
        # [1,2,3,4] -> upper bound = total(piles)
        #  
        # [1,4,3,2]

        # search between 1, max(piles)
        l, k = 1, max(piles)
        while l < k:
            m = (l + k) // 2
            total = 0
            # print('l', l, 'k', k, 'm', m)

            for x in piles:
                total += math.ceil(x / m)
            
            # print('total', total)
            if total > h:
                l = m + 1 
            else:
                k = m
        
        return k