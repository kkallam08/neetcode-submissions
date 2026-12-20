from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = defaultdict(int)
        for i in range (len(s)):
            letters[s[i]] += 1

        for j in range (len(t)):
            letters[t[j]] -= 1

        if all(value == 0 for value in letters.values()):
            return True
        return False

        

        