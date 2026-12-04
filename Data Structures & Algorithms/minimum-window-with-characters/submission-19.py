class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq_map = {}

        for c in t:
            freq_map[c] = 1 + freq_map.get(c,0)

            # X : 1 Y : 1 Z :1

        l = 0
        res_len = float('inf')
        res = [-1,-1]
        window_map = {}
        have = 0
        need = len(freq_map)
        for r in range(len(s)):
            curr_char = s[r]
            window_map[curr_char] = 1 + window_map.get(curr_char, 0)

            if curr_char in t:
                if window_map[curr_char] == freq_map[curr_char]:
                    have +=1
            
            while have == need:
                window_map[s[l]] = window_map.get(s[l], 0) - 1
                
                if r-l+1 < res_len:
                    res_len = r-l+1
                    res[0] = l
                    res[1] = r

                if s[l] in t:
                    if window_map[s[l]] < freq_map[s[l]]:
                        have-=1
                
                l+=1

        return s[res[0]:res[1]+1]  