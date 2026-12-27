from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramList = defaultdict(list[str])

        for i in range (len(strs)): 
            charList = [0] * 26
            for j in range (len(strs[i])):
                charList[ord(strs[i][j]) - ord('a')] += 1

            anagramList[tuple(charList)].append(strs[i])

        
        return list(anagramList.values())
        