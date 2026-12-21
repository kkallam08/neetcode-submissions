from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list[str])
        for i in range (len(strs)): 
            sorted_s = ''.join(sorted(strs[i]))
            anagrams[sorted_s].append(strs[i]) #NOT +=, each key correpsonds to a list of strings

        return list(anagrams.values())