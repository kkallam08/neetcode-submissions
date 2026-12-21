from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list[str])
        for i in range (len(strs)): 
            charList = [0] * 26

            for j in range (len(strs[i])):
                charList[ord(strs[i][j])-97]+=1
            
            anagrams[tuple(charList)].append(strs[i]) 

        return list(anagrams.values())