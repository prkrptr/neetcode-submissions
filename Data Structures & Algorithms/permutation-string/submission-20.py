class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        check_map = {}

        for c in s1:
            check_map[c] = 1 + check_map.get(c,0)
        
        l = 0
        window_map = {}
        for r in range(len(s2)):
            
            window_map[s2[r]] = 1 + window_map.get(s2[r],0)

            if r-l+1 >= len(s1):
                if check_map == window_map:
                    return True

                window_map[s2[l]] = window_map.get(s2[l],0) - 1
                
                if window_map[s2[l]] == 0:
                    del window_map[s2[l]]

                l+=1
        
        return False