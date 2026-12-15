class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        l = 0
        window_map = {}
        for r in range(len(s)):
            curr_char = s[r]

            if curr_char in window_map:
                l = max(window_map[curr_char]+1, l)
            
            window_map[curr_char] = r
            
            max_len = max(max_len,r-l+1)
            
            
        
        return max_len
