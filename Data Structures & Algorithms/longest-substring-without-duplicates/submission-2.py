class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        max_len = 1
        max_str = set(s[0])

        l, r = 0, 1
        while r < len(s):
            if s[r] not in max_str:
                max_str.add(s[r])
                max_len = max(max_len, len(max_str))
                r += 1
            else:
                max_str.remove(s[l])
                l += 1 
        
        return max_len
            
        