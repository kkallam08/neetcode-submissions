from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = defaultdict(int)
        for i in range (len(s)):
            letters[s[i]] += 1

        for j in range (len(t)):
            letters[t[j]] -= 1

        #anagrams would have the same amount of letters, thus all the values in the hash
        #map should be 0 
        if len(set(letters.values())) == 1 and 0 in            set(letters.values()):
            return True

        #need to specifiy teat the values are being converted, rather than the keys

        return False

        

        