from collections import defaultdict


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        number_map = defaultdict(int)
        for i in nums: 
            number_map[i] += 1
        
        numberFreq = number_map.values()

        for j in numberFreq:
            if j != 1:
                return True
        
        return False
        

        