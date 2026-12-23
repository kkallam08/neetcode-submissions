from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        otherIndex = defaultdict(int)

        for i in range (len(nums)): 
            corresponding = target - nums[i]
            if corresponding in otherIndex.keys():
                return [otherIndex[corresponding], i]
            otherIndex[nums[i]]=i
    
