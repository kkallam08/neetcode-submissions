from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagramsMap = defaultdict(str)
        
        sortedS = ''.join(sorted(s))

        anagramsMap[sortedS] +=s

        if ''.join(sorted(t)) in set(anagramsMap.keys()):
            return True

        return False