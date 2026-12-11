class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # does the consecutive num exist? if so add to final count

        # build set for O(1) lookup and no dupes -> O(n)
        #  x have 1 or -1? yes top cons = 2, cons_lst = [0, 1]
        # [0, 4, 2, 1]
        #     x have 3 or 5? no
        # [0, 4, 2, 1]
        #        x have 1 or 3 yes, 
        # [0, 4, 2, 1]

        # [1, 2, 0, 4]
        # {1: [1, 2]}
        # {1: [1, 2], 2: [2]}


        num_set = set(nums) # reduce dupes, constant lookup
        # cons_hash = defaultdict(list)
        longest = 0
        for n in num_set:
            if n - 1 not in num_set:
                length = 1
                while n + length in num_set:
                    length += 1
                longest = max(longest, length)
        
        return longest
