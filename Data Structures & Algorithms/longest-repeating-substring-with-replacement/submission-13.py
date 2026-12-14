class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_count = {}

        l = 0
        max_count = 0
        count = 0
        for r in range(len(s)):
            curr_char = s[r]
            char_count[curr_char] = 1 + char_count.get(curr_char, 0)


            count = max(char_count[curr_char], count)
            window = r - l + 1
            replacements = window - count
            
            if replacements <= k:
                max_count = max(window, max_count)
            elif replacements > k:
                
                char_count[s[l]] = char_count.get(s[l], 0) - 1
                l+=1

        
        return max_count

