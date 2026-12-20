class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for i in range(len(strs)):
            curr_str = "".join(sorted(strs[i]))

            if curr_str in anagrams:
                anagrams[curr_str].append(strs[i])
            else:
                anagrams[curr_str] = [strs[i]]
            
        return list(anagrams.values())
