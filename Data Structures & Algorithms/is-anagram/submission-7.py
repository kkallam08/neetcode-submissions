from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        sMap = defaultdict(int)

        for i in range (len(s)): 
            sMap[s[i]] += 1
        
        for j in range (len(t)): 
            sMap[t[j]] -= 1

        if len(set(sMap.values())) == 1 and 0 in set(sMap.values()):
            return True


        return False